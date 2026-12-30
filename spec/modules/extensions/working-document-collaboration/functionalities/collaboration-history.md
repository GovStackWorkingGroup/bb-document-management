---
description: Collaborators see who created, changed, moved, shared or deleted a Working Document, and when.
---

# Collaboration History

* **Module:** [Working Document Collaboration (extension)](../introduction.md)
* **Capabilities:** Accountability, Collaborative Authoring

## Introduction

Collaboration History is a lighter form of the activity trail that Records Management requires. It records no read events and needs no protection against alteration, but it lets collaborators answer the everyday question of who changed what.

What a software solution records is the creation of a Working Document, each new Version, and each rename, move, share and delete. Comparing two Versions, or the change tracking of the editor, shows what changed in the content.

## Requirements

This functionality has 3 requirements: 2 REQUIRED and 1 RECOMMENDED.

##### req-73: The DMS records the creation, each new Version, and each rename, move, share and delete of a Working Document with actor and UTC timestamp. <a href="#req-73" id="req-73"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

A new Version is a saved change of content, such as a save, an upload of new content or the end of a co-editing session ([req-64](collaborative-editing.md#req-64)). Individual keystrokes are not recorded.

***

##### req-74: The DMS shows the activity history of a Working Document to its collaborators. <a href="#req-74" id="req-74"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-75: The DMS returns the activity history of a Working Document through its API. <a href="#req-75" id="req-75"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED
