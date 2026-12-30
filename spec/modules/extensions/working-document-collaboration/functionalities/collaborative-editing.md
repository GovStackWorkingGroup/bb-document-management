---
description: Officials and invited partners draft and revise Working Documents together, at the same time and from any device, without exchanging copies by email.
---

# Collaborative Editing

* **Module:** [Working Document Collaboration (extension)](../introduction.md)
* **Capabilities:** Collaborative Authoring, Document Exchange

## Introduction

A Working Document is a Document still being created or revised, editable by several people at once without a mandatory process. Collaborative Editing provides what that needs: creation in common office formats ([req-62](#req-62)), simultaneous editing in a browser ([req-63](#req-63)), a new Version for every saved result ([req-64](#req-64)), previews ([req-65](#req-65)), synchronisation with desktop and mobile clients ([req-66](#req-66)) and editing by guests ([req-67](#req-67)).

Co-editing may be built in or provided by a connected office editor. The DMS remains responsible for storage, Versions and permissions.

Federated sharing ([req-72](#req-72)), for example through Open Cloud Mesh, lets an organisation share with partners at other institutions while keeping the master copy.

## Workflows

### A briefing note is drafted by three officials

This is a generic workflow, not tied to one service. Official A creates a briefing note for the minister from a template and gives a colleague, official B, permission to write. Both edit the note in their browsers at the same time. The DMS saves the result of the session as a new Version, and tells A about B's changes. A third official joins in the same way.

```mermaid
sequenceDiagram
  participant A as Official A
  participant D as DMS
  participant B as Official B
  A->>D: Create Working Document from template (req-68)
  A->>D: Grant B write permission (req-38)
  A->>D: Edit in browser
  B->>D: Edit in browser at the same time (req-63)
  D-->>D: Save result as new Version (req-64)
  D-->>A: Notify of B's changes (req-71)
```

## Requirements

This functionality has 11 requirements: 5 REQUIRED and 6 RECOMMENDED.

##### req-62: The DMS creates a new, empty Working Document in common office formats. <a href="#req-62" id="req-62"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

The software provider declares the formats the software solution supports.

***

##### req-63: The DMS lets two or more users edit the same Working Document at the same time in a web browser, through a built-in or connected editor. <a href="#req-63" id="req-63"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

A connected editor MAY be attached through the Web Application Open Platform Interface (WOPI).

***

##### req-64: The DMS saves the result of a co-editing session as a new Version. <a href="#req-64" id="req-64"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-65: The DMS displays a preview of PDF, image and common office formats without downloading the File. <a href="#req-65" id="req-65"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

The software provider declares the formats the software solution supports.

***

##### req-66: The DMS synchronises Containers with desktop and mobile clients and applies the same permissions there as on the web. <a href="#req-66" id="req-66"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-67: The DMS lets a person without an account in the organisation edit a shared Working Document through a link or guest access. <a href="#req-67" id="req-67"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-68: The DMS creates a Working Document from a stored template. <a href="#req-68" id="req-68"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-69: The DMS locks a File for exclusive editing by one user and releases the lock on request or after a configured time-out. <a href="#req-69" id="req-69"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-70: The DMS attaches comments to a Working Document and returns them with author and UTC timestamp. <a href="#req-70" id="req-70"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-71: The DMS notifies the collaborators on a Working Document when it is changed or commented on. <a href="#req-71" id="req-71"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-72: The DMS shares a Container with a user at another organisation, who signs in with the account of their own organisation, without an account created in this DMS. <a href="#req-72" id="req-72"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

The protocol is not fixed. An example is Open Cloud Mesh (OCM).
