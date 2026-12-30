# GitBook publishing branch

The branch `gitbook-1.0-rc` publishes version 1.0-rc of this specification to GitBook, so that it can be read at <https://specs.govstack.global/>.

GitBook shows only what is in `spec/`. That folder is generated from the sources in this repository, because GitBook does not read the GovStack layout: it hides the front matter that holds the requirements, and cannot show `terminology.yml`. Never edit `spec/` by hand.

| Source | In `spec/` |
|---|---|
| `toc.yml` | `SUMMARY.md`, the navigation. Each module is a group |
| `metadata.yml`, `authors.yml`, *How to comment* in `RELEASE_NOTES.md` | `README.md`, the first page |
| `introduction/*.md`, `modules/**/*.md` | The same folders, with `-` instead of `_` in file names |
| `requirements` in the front matter of a functionality | A *Requirements* section. The number, the statement and the level stand out, the other classifiers are plain text. A divider separates the requirements. `#req-1` links to a requirement |
| Mentions such as `req-1` in the text | Links to the requirement |
| `introduction/terminology.yml` | `introduction/terminology.md`, one heading per term |
| `RELEASE_NOTES.md`, `CHANGELOG.md` | `versions/` |
| `assets/` | `.gitbook/assets/` |

## Update the published text

1. Change the sources on `development`, and merge `development` into this branch.
2. Regenerate `spec/` and check it. This needs Python 3.9 or later.

   ```sh
   pip install pyyaml
   python3 scripts/build_gitbook.py
   python3 scripts/build_gitbook.py --check
   ```

3. Commit `spec/` with the sources and push. GitBook picks up the push.

The workflow *GitBook build check* runs the same check on every push to a branch whose name starts with `gitbook`. It fails when `spec/` is out of date or a link is broken.

## Connect GitBook, once

This needs admin access to the space in the GovStack organisation on GitBook, and the GitBook app on GitHub needs access to this repository.

1. Create an empty space, for example "Document Management".
2. In the space header, select **Set up** next to **Git Sync**, then **GitHub Sync**. If GitBook asks for a scope, choose **Space Git Sync**.
3. Select the repository `GovStackWorkingGroup/bb-document-management` and the branch `gitbook-1.0-rc`. Leave the project directory empty: `.gitbook.yaml` points GitBook to `spec/`.
4. Choose the direction **GitHub → GitBook** for the first sync. The other direction would write the empty space into this branch.
5. In the site behind specs.govstack.global, add the space to the section group *Building Blocks* with the path `document-management`, as `url` in `metadata.yml` says, and publish the site.

Do not edit the pages in GitBook. Git Sync works in both directions and writes such edits into `spec/`, where the next build overwrites them.

For a later version, create a new branch, for example `gitbook-1.0`, and add it to the section as a variant.
