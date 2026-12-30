#!/usr/bin/env python3
"""Build the GitBook version of this specification into ./spec/.

The GovStack source layout (toc.yml, metadata.yml, authors.yml, introduction/, modules/,
assets/, RELEASE_NOTES.md, CHANGELOG.md) stays the single source of truth. This script
derives a GitBook Git Sync tree from it:

    .gitbook.yaml                 root: ./spec/
    spec/README.md                landing page (metadata.yml, authors.yml, RELEASE_NOTES.md)
    spec/SUMMARY.md               navigation (from toc.yml)
    spec/introduction/*.md        pages (*.yml -> *.md)
    spec/modules/**/*.md          module introductions and functionalities; the requirements
                                  in the front matter become a "Requirements" section
    spec/versions/*.md            release notes and changelog
    spec/.gitbook/assets/*        images (copied from assets/)

Requirement text, numbers and classifiers are carried over unchanged. Mentions such as
"req-12" become links to the requirement.

Usage:
    python3 scripts/build_gitbook.py           # (re)generate spec/
    python3 scripts/build_gitbook.py --check   # fail if spec/ is out of date or has broken links

Requires PyYAML (pip install pyyaml). Based on the script of the same name in
GovStackWorkingGroup/ra-trust-framework, branch gitbook.
"""

from __future__ import annotations

import argparse
import os
import posixpath
import re
import shutil
import sys
import tempfile
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

REPO = Path(__file__).resolve().parent.parent
OUT_DIR_NAME = "spec"
ASSETS_REL = ".gitbook/assets"
VERSION_PAGES = {"RELEASE_NOTES.md": "versions/release-notes.md", "CHANGELOG.md": "versions/changelog.md"}

NEW_SITE = "https://beta.specs.govstack.global/"
LEVEL_COLOURS = {"REQUIRED": "orange", "RECOMMENDED": "blue"}

FRONT_MATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", re.S)
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
HEADING_ANCHOR = re.compile(r'\s*<a href="#[^"]*" id="([^"]+)"></a>$')
LINK = re.compile(r"(!?)\[((?:\\.|[^\]\\])*)\]\(([^)\s]+)\)")
IMAGE_ONLY = re.compile(r"^\s*!\[((?:\\.|[^\]\\])*)\]\(([^)\s]+)\)\s*$")
# Parts of a line in which "req-12" is not turned into a link: code spans, links, autolinks.
PROTECTED = re.compile(r"(`[^`]*`|!?\[(?:\\.|[^\]\\])*\]\([^)\s]+\)|<https?:[^>]*>)")
# "req-12" on its own. "govstack-cfr-data#req-7" belongs to another publication.
REQ_MENTION = re.compile(r"(?<![\w#-])req-(\d+)\b")

problems: list[str] = []


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def read(path: str | Path) -> str:
    return (REPO / path).read_text(encoding="utf-8")


def load(path: str) -> dict:
    return yaml.safe_load(read(path)) or {}


def one_line(text: object) -> str:
    return " ".join(str(text or "").split())


def kebab(stem: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", stem.lower()).strip("-")


def output_path(src: str) -> str:
    """introduction/technical_overview.md -> introduction/technical-overview.md, *.yml -> *.md."""
    if src in VERSION_PAGES:
        return VERSION_PAGES[src]
    folder, name = posixpath.split(src)
    return posixpath.join(folder, kebab(posixpath.splitext(name)[0]) + ".md")


def strip_md(text: str) -> str:
    text = LINK.sub(lambda m: m.group(2), text)
    return re.sub(r"[*_`]", "", text).strip()


def github_slug(text: str) -> str:
    return re.sub(r"[^\w\- ]", "", strip_md(text).lower()).replace(" ", "-")


def gitbook_slug(text: str) -> str:
    """Anchor GitBook generates for a heading: dots stay, other punctuation goes, and a
    heading that starts with a digit gets the prefix "id-". A heading can set its own anchor."""
    if own := HEADING_ANCHOR.search(text):
        return own.group(1)
    s = re.sub(r"[^\w\-. ]", "", strip_md(text).lower())
    s = re.sub(r"\s+", "-", s.strip())
    return f"id-{s}" if s[:1].isdigit() else s


def headings_of(markdown: str) -> list[str]:
    out, fenced = [], False
    for line in markdown.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        m = None if fenced else HEADING.match(line)
        if m:
            out.append(m.group(2))
    return out


def split_front_matter(text: str) -> tuple[dict, str]:
    m = FRONT_MATTER.match(text)
    return (yaml.safe_load(m.group(1)) or {}, text[m.end():]) if m else ({}, text)


def front_matter(**fields: str) -> str:
    return "---\n" + yaml.safe_dump(fields, allow_unicode=True, sort_keys=False, width=100000) + "---\n"


def rel(from_page: str, to_path: str) -> str:
    """Relative link between two paths inside spec/ (both relative to spec/)."""
    return posixpath.relpath(to_path, start=posixpath.dirname(from_page) or ".")


# --------------------------------------------------------------------------- #
# Source model
# --------------------------------------------------------------------------- #
class Page:
    def __init__(self, src: str, module: str | None = None):
        self.src = src  # relative to the repository
        self.out = output_path(src)  # relative to spec/
        self.module = module  # "core", "extensions/<id>" or None
        self.is_introduction = bool(module) and posixpath.basename(src) == "introduction.md"
        self.meta: dict = {}
        self.anchors: dict[str, str] = {}  # GitHub anchor -> GitBook anchor
        raw = read(src)
        if src.endswith((".yml", ".yaml")):
            self.body = raw
            self.title = posixpath.splitext(posixpath.basename(src))[0].replace("_", " ").title()
            return
        self.meta, self.body = split_front_matter(raw)
        self.body = self.body.strip("\n")
        first, _, rest = self.body.partition("\n")
        h1 = re.match(r"#\s+(.+?)\s*$", first)
        if h1:  # GitBook takes the page title from the only H1, which is written again below
            self.body = rest.strip("\n")
        self.title = h1.group(1) if h1 else str(self.meta.get("title") or self.src)
        for h in headings_of(self.body):
            self.anchors.setdefault(github_slug(h), gitbook_slug(h))


class Book:
    def __init__(self) -> None:
        self.meta = load("metadata.yml")
        self.groups: list[tuple[str, list[Page]]] = []
        toc = load("toc.yml")["toc"]
        self.groups.append(("Introduction", [Page(f"introduction/{f}") for f in toc["introduction"]]))
        for entry in toc["modules"]:
            for module, files in entry.items():
                pages = [Page(f"modules/{module}/{f}", module) for f in files]
                if not pages or not pages[0].is_introduction:
                    sys.exit(f"toc.yml: {module} does not start with introduction.md")
                self.groups.append((pages[0].title, pages))
        if toc.get("resources"):
            self.groups.append(("Resources", [Page(f"resources/{f}") for f in toc["resources"]]))
        self.groups.append(("Versions", [Page(f) for f in VERSION_PAGES if (REPO / f).is_file()]))

        self.pages = {p.src: p for _, pages in self.groups for p in pages}
        self.modules = {p.module: p for p in self.pages.values() if p.is_introduction}
        self.capabilities = {c["id"]: c["title"] for c in self.meta.get("capabilities") or []}
        self.requirements: dict[str, str] = {}  # number -> page inside spec/
        for p in self.pages.values():
            for r in p.meta.get("requirements") or []:
                number = str(r.get("id") or "")
                if not number:
                    sys.exit(f"{p.src}: a requirement has no id")
                if number in self.requirements:
                    sys.exit(f"{p.src}: requirement {number} exists twice")
                self.requirements[number] = p.out
        self.title = f"{self.meta['name']} Building Block Specification"
        versions = self.meta.get("versions") or [{}]
        self.version = next((v for v in versions if v.get("latest")), versions[0])

    # -- links ---------------------------------------------------------------
    def target(self, target: str, page_src: str, page_out: str) -> str:
        if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
            return target
        path, _, anchor = target.partition("#")
        page = self.pages.get(page_src)
        if not path:
            return "#" + (page.anchors.get(anchor, anchor) if page else anchor)
        source = posixpath.normpath(posixpath.join(posixpath.dirname(page_src), path))
        if source.startswith("assets/"):
            return rel(page_out, f"{ASSETS_REL}/{source[len('assets/'):]}")
        dest = self.pages.get(source)
        if dest is None:
            problems.append(f"{page_src}: link to {target!r}, which is not a page of the book")
            return target
        return rel(page_out, dest.out) + (f"#{dest.anchors.get(anchor, anchor)}" if anchor else "")

    def inline(self, text: str, page_src: str, page_out: str) -> str:
        """Rewrite links, and link mentions of requirements."""
        def mention(m: re.Match) -> str:
            dest = self.requirements.get(m.group(1))
            if dest is None:
                problems.append(f"{page_src}: {m.group(0)} does not exist")
                return m.group(0)
            return f"[{m.group(0)}]({'' if dest == page_out else rel(page_out, dest)}#{m.group(0)})"

        def link(m: re.Match) -> str:
            return f"{m.group(1)}[{m.group(2)}]({self.target(m.group(3), page_src, page_out)})"

        parts = PROTECTED.split(text)
        for i, part in enumerate(parts):
            parts[i] = LINK.sub(link, part) if i % 2 else REQ_MENTION.sub(mention, part)
        return "".join(parts)

    def markdown(self, body: str, page_src: str, page_out: str) -> str:
        out, fenced = [], False
        for line in body.splitlines():
            if line.lstrip().startswith("```"):
                fenced = not fenced
                out.append(line)
            elif fenced or HEADING.match(line):
                out.append(line)
            elif image := IMAGE_ONLY.match(line):
                alt = image.group(1).replace('"', "&quot;")
                src = self.target(image.group(2), page_src, page_out)
                out.append(f'<figure><img src="{src}" alt="{alt}"><figcaption></figcaption></figure>')
            else:
                out.append(self.inline(line, page_src, page_out))
        return "\n".join(out).strip()

    # -- pages ---------------------------------------------------------------
    def module_facts(self, page: Page) -> list[str]:
        if page.is_introduction:
            if page.module == "core":
                return []
            facts = [f"* **Extension id:** `{page.meta['id']}`", f"* **Status:** `{page.meta.get('status', 'DRAFT')}`"]
            if page.meta.get("requires"):
                facts.append("* **Requires:** " + ", ".join(
                    f"[{self.modules[f'extensions/{r}'].title}]({rel(page.out, self.modules[f'extensions/{r}'].out)})"
                    for r in page.meta["requires"]))
            return facts
        if not page.module:
            return []
        module = self.modules[page.module]
        for c in page.meta.get("realises") or []:
            if c not in self.capabilities:
                problems.append(f"{page.src}: unknown capability {c!r}")
        return [f"* **Module:** [{module.title}]({rel(page.out, module.out)})",
                "* **Capabilities:** " + ", ".join(self.capabilities.get(c, c) for c in page.meta.get("realises") or [])]

    def documentation(self, text: str, page: Page) -> str:
        """A source line that ends a sentence ends a paragraph; list items stay a list."""
        out = ""
        for line in (x.strip() for x in text.strip().splitlines()):
            if not line:
                continue
            item, previous = line.startswith("- "), out.rsplit("\n", 1)[-1]
            if not out:
                out = line
            elif item:
                out += ("\n" if previous.startswith("- ") else "\n\n") + line
            elif re.search(r"[.:;?!]$", previous):
                out += "\n\n" + line
            else:
                out += " " + line
        return self.markdown(out, page.src, page.out)

    def requirement(self, r: dict, page: Page) -> str:
        """The number, the statement and the level stand out; the other classifiers are plain text.

        The number and the statement are a heading, so that readers can link to it as #req-1. It is a heading of
        the lowest level, which GitBook leaves out of the page outline.
        """
        anchor = f"req-{r['id']}"
        level = '<mark style="background-color:{};">**{}**</mark>'.format(LEVEL_COLOURS[r["level"]], r["level"])
        facts = [f"{field.capitalize()}: {r[field]}"
                 for field in ("observability", "mutability", "interaction", "status") if r.get(field)]
        parts = [f"##### {anchor}: {one_line(r['statement'])} " + f'<a href="#{anchor}" id="{anchor}"></a>',
                 " · ".join([level, *facts])]
        if r.get("contract"):
            parts.append(f"Contract: {one_line(r['contract'])}")
        if r.get("documentation"):
            parts.append(self.documentation(str(r["documentation"]), page))
        return "\n\n".join(parts)

    def render(self, page: Page) -> str:
        if page.src.endswith((".yml", ".yaml")):
            return self.render_terminology(page)
        parts = []
        if page.meta.get("description"):
            parts.append(front_matter(description=one_line(page.meta["description"])))
        parts.append(f"# {page.title}")
        if facts := self.module_facts(page):
            parts.append("\n".join(facts))
        parts.append(self.markdown(page.body, page.src, page.out))
        if requirements := page.meta.get("requirements"):
            required = sum(r["level"] == "REQUIRED" for r in requirements)
            count = f"{len(requirements)} requirement{'s' if len(requirements) != 1 else ''}"
            parts.append(f"## Requirements\n\nThis functionality has {count}: "
                         f"{required} REQUIRED and {len(requirements) - required} RECOMMENDED.")
            # A divider between two requirements, not before the first or after the last.
            parts.append("\n\n***\n\n".join(self.requirement(r, page) for r in requirements))
        return "\n\n".join(parts)

    def render_terminology(self, page: Page) -> str:
        terms = yaml.safe_load(page.body).get("terms") or []
        known = {t["term"].lower(): gitbook_slug(t["term"]) for t in terms}

        def text(value: object) -> str:
            return self.inline(one_line(value), page.src, page.out)

        parts = [f"# {page.title}"]
        for t in terms:
            parts += [f"## {t['term']}", text(t["definition"])]
            facts = [f"* Abbreviation: {t['abbreviation']}"] if t.get("abbreviation") else []
            facts += [f"* Note {i} to entry: {text(n)}" for i, n in enumerate(t.get("notes") or [], 1)]
            if t.get("source"):
                facts.append(f"* Source: {text(t['source'])}{', modified' if t.get('origin') == 'adapted' else ''}")
            if t.get("related"):
                for r in t["related"]:
                    if r.lower() not in known:
                        problems.append(f"{page.src}: related term {r!r} is not defined")
                facts.append("* Related terms: " + ", ".join(f"[{r}](#{known.get(r.lower(), '')})" for r in t["related"]))
            if facts:
                parts.append("\n".join(facts))
        return "\n\n".join(parts)

    def how_to_comment(self) -> str:
        """The first two paragraphs of "How to comment" in the release notes."""
        body = self.pages["RELEASE_NOTES.md"].body if "RELEASE_NOTES.md" in self.pages else ""
        m = re.search(r"^#+\s+How to comment\s*\n(.*?)(?=^#|\Z)", body, re.S | re.M)
        return "\n\n".join(re.split(r"\n\s*\n", m.group(1).strip())[:2]) if m else ""

    def render_landing(self) -> str:
        meta, version = self.meta, self.version
        hint = [f"**Version {version.get('version')}.** {one_line(version.get('short_description'))}"]
        if comment := self.how_to_comment():
            hint.append(self.markdown(comment, "RELEASE_NOTES.md", "README.md"))
        remark = (f"This is a simplified view. The properly rendered version, according to the new structure of "
                  f"GovStack specifications, is on the new specification website: <{NEW_SITE}>.")
        facts = [("Identifier", f"`{meta['urn']}`"), ("Owner", f"`{meta['owner_group']}`"),
                 ("Version", version.get("version")), ("Release date", version.get("release_date") or "Not yet released"),
                 ("Specification maturity", meta.get("maturity")),
                 ("Repository", f"[{meta['repository'].split('//')[-1]}]({meta['repository']})")]
        parts = [front_matter(description=f"Version {version.get('version')}"), f"# {self.title}",
                 '{% hint style="info" %}\n' + "\n\n".join(hint) + "\n{% endhint %}",
                 '{% hint style="warning" %}\n' + remark + "\n{% endhint %}",
                 one_line(meta.get("abstract")), "\n".join(f"* **{k}:** {v}" for k, v in facts), "## Contents"]
        for title, pages in self.groups:
            parts.append(f"**{title}**\n\n" + "\n".join(f"* [{self.label(p)}]({p.out})" for p in pages))
        people = load("authors.yml").get("authors") or []
        parts.append("## Authors and contributors")
        named = {role: [p["name"] for p in people if role in p["roles"]] for role in ("Author", "Editor", "Contributor")}
        others = [n for n in named["Contributor"] if n not in named["Author"] + named["Editor"]]
        for label, names in (("Authors", named["Author"]), ("Editors", named["Editor"]), ("Further contributors", others)):
            if names:  # in the order of authors.yml
                parts.append(f"**{label}:** {', '.join(names)}")
        return "\n\n".join(parts)

    @staticmethod
    def label(page: Page) -> str:
        return "Introduction" if page.is_introduction else page.title

    def render_summary(self) -> str:
        parts = ["# Table of contents", f"* [{self.title}](README.md)"]
        for title, pages in self.groups:
            parts.append(f"## {title}")
            parts.append("\n".join(
                f"* [{p.title}]({p.out}" + (f' "{self.label(p)}"' if self.label(p) != p.title else "") + ")"
                for p in pages))
        return "\n\n".join(parts)


# --------------------------------------------------------------------------- #
# Validation of the generated tree
# --------------------------------------------------------------------------- #
def validate(out: Path, book: Book) -> list[str]:
    errors = []
    texts = {f: f.read_text(encoding="utf-8") for f in sorted(out.rglob("*.md"))}
    anchors = {f: {gitbook_slug(h) for h in headings_of(t)} for f, t in texts.items()}
    for f, text in texts.items():
        name = f.relative_to(out).as_posix()
        prose = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
        prose = re.sub(r"`[^`\n]*`", "", prose)
        for t in [m.group(1) for m in re.finditer(r"\]\(([^)\s]+)", prose)] + re.findall(r'<img src="([^"]+)"', prose):
            if re.match(r"^[a-z][a-z0-9+.-]*:", t, re.I):
                continue
            path, _, anchor = t.partition("#")
            dest = Path(os.path.normpath(f.parent / path)) if path else f
            if not dest.is_file():
                errors.append(f"{name}: missing target {t}")
            elif anchor and anchor not in anchors.get(dest, set()):
                errors.append(f"{name}: missing anchor {t}")
        if name != "SUMMARY.md" and len(re.findall(r"^# ", prose, re.M)) != 1:
            errors.append(f"{name}: does not have exactly one H1")
    listed = re.findall(r"\]\(([^)\s]+\.md)", texts[out / "SUMMARY.md"])
    if len(listed) != len(set(listed)):
        errors.append("SUMMARY.md: a page is listed twice")
    for name in {f.relative_to(out).as_posix() for f in texts} - set(listed) - {"SUMMARY.md"}:
        errors.append(f"SUMMARY.md: {name} is not listed")
    for number, page in book.requirements.items():
        if f"req-{number}" not in anchors[out / page]:
            errors.append(f"{page}: requirement {number} is missing")
    return errors


# --------------------------------------------------------------------------- #
# Build
# --------------------------------------------------------------------------- #
def build(out: Path) -> Book:
    book = Book()
    files = {p.out: book.render(p) for p in book.pages.values()}
    files["README.md"] = book.render_landing()
    files["SUMMARY.md"] = book.render_summary()
    written = set()
    for name, text in files.items():
        dest = out / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(re.sub(r"\n{3,}", "\n\n", text).rstrip() + "\n", encoding="utf-8")
        written.add(dest)
    for asset in sorted((REPO / "assets").rglob("*")):
        if asset.is_file() and not asset.name.startswith("."):
            dest = out / ASSETS_REL / asset.relative_to(REPO / "assets")
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(asset, dest)
            written.add(dest)
    # Remove only outdated files. Deleting the whole folder first fails when a synchronisation
    # client such as OneDrive holds one of its folders open.
    for f in [f for f in out.rglob("*") if f.is_file()]:
        if f not in written:
            f.unlink()
    return book


def differences(fresh: Path, current: Path) -> list[str]:
    def tree(root: Path) -> dict[str, bytes]:
        # Line endings depend on the checkout, so they are not compared in text files.
        return {f.relative_to(root).as_posix(): f.read_bytes().replace(b"\r\n", b"\n") if f.suffix == ".md" else f.read_bytes()
                for f in root.rglob("*") if f.is_file()}
    a, b = tree(fresh), tree(current) if current.is_dir() else {}
    return sorted(name for name in a.keys() | b.keys() if a.get(name) != b.get(name))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="fail if spec/ differs from a fresh build")
    args = parser.parse_args()
    target = REPO / OUT_DIR_NAME
    if args.check:
        with tempfile.TemporaryDirectory() as tmp:
            fresh = Path(tmp) / OUT_DIR_NAME
            errors = validate(fresh, build(fresh))
            errors += [f"{OUT_DIR_NAME}/{name} is out of date; run scripts/build_gitbook.py"
                       for name in differences(fresh, target)]
    else:
        errors = validate(target, build(target))
    for e in problems + errors:
        print(f"error: {e}", file=sys.stderr)
    if problems or errors:
        return 1
    print(f"{OUT_DIR_NAME}/ " + ("is up to date, no broken links" if args.check else "generated, no broken links"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
