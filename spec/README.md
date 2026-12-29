---
description: Version 1.0-rc
---

# Document Management Building Block Specification

{% hint style="info" %}
**Version 1.0-rc.** Release candidate for public review, with a File Management core and the extensions Working Document Collaboration and Records Management, at specification maturity 1.

The public review runs from 5 January to **20 January 2027**.

Open an issue at <https://github.com/GovStackWorkingGroup/bb-document-management/issues>. Name the requirement or section you comment on, for example "[req-9](modules/core/functionalities/file-storage.md#req-9)", and say what you would change and why.
{% endhint %}

{% hint style="warning" %}
This is a simplified view. The properly rendered version, according to the new structure of GovStack specifications, is on the new specification website: <https://beta.specs.govstack.global/>.
{% endhint %}

The Document Management Building Block keeps the documents and files of government services and administrations under control through their whole life. It is divided into three modules. The File Management core, which every conformant software solution meets, stores documents under stable identifiers with their versions and metadata, finds them again and controls who may reach them. The Working Document Collaboration extension adds simultaneous editing. The Records Management extension adds records processes, classification, retention, disposition and archival transfer.

* **Identifier:** `govstack:spec:bb:dms`
* **Owner:** `govstack:wg:dms`
* **Version:** 1.0-rc
* **Release date:** 2027-01-05
* **Specification maturity:** 1
* **Repository:** [github.com/GovStackWorkingGroup/bb-document-management](https://github.com/GovStackWorkingGroup/bb-document-management)

## Contents

**Introduction**

* [Purpose](introduction/purpose.md)
* [Scope](introduction/scope.md)
* [Technical Overview](introduction/technical-overview.md)
* [Terminology](introduction/terminology.md)
* [References](introduction/references.md)

**File Management (core)**

* [Introduction](modules/core/introduction.md)
* [File Storage](modules/core/functionalities/file-storage.md)
* [Metadata and Search](modules/core/functionalities/metadata-and-search.md)
* [Access Control](modules/core/functionalities/access-control.md)
* [File Sharing](modules/core/functionalities/file-sharing.md)
* [Integration and Events](modules/core/functionalities/integration-and-events.md)
* [Usage Reporting](modules/core/functionalities/usage-reporting.md)

**Working Document Collaboration (extension)**

* [Introduction](modules/extensions/working-document-collaboration/introduction.md)
* [Collaborative Editing](modules/extensions/working-document-collaboration/functionalities/collaborative-editing.md)
* [Collaboration History](modules/extensions/working-document-collaboration/functionalities/collaboration-history.md)

**Records Management (extension)**

* [Introduction](modules/extensions/records-management/introduction.md)
* [Records Capture](modules/extensions/records-management/functionalities/records-capture.md)
* [Records Processes](modules/extensions/records-management/functionalities/records-processes.md)
* [Classification and Retention](modules/extensions/records-management/functionalities/classification-and-retention.md)
* [Archival Preservation](modules/extensions/records-management/functionalities/archival-preservation.md)
* [Records Audit Trail](modules/extensions/records-management/functionalities/records-audit-trail.md)
* [Inter-agency Document Exchange](modules/extensions/records-management/functionalities/document-exchange.md)

**Versions**

* [Release Notes](versions/release-notes.md)
* [Changelog](versions/changelog.md)

## Authors and contributors

**Authors:** Holger Angenent, Tobias Bahner, Hannes Linno, Nico Lück, Tumelo Joy Modisane, Marcel Wunderlich

**Editors:** Nico Lück, Friederike Zelke

**Further contributors:** Amelie Adelberger, Dennis Bengs, Ali González-García, Hanaa Hammad, Eneli Järve, Neena Kaiser, Giuseppe Lo Presti, Martin Mai, Evelyn Meres Morales, Max Mohr, Felixie Rafalimanana, Jacqueline Romio, Kristo Vaher, Kert Valbet, Jure Zakotnik
