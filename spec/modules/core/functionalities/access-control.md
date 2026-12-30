---
description: Each document is reachable only by the people and services entitled to it, and the same rules hold whichever way it is reached.
---

# Access Control

* **Module:** [File Management (core)](../introduction.md)
* **Capabilities:** Access Protection

## Introduction

Access Control decides who may read, change, delete or share an item. Permissions are granted to users, groups and service identities and can be revoked ([req-38](#req-38)). They are inherited from Containers ([req-39](#req-39)) and visible to those who manage them ([req-40](#req-40)). The same rules apply on every channel the software solution offers ([req-41](#req-41)), so that a document hidden in the web interface cannot be found through search or a synchronisation client.

Authentication, token handling and transport security are inherited from govstack-cfr-security and are not restated here.

A grant to a named user or group is how a document is shared inside the organisation. Links and redacted copies are in *File Sharing*. Records Documents add class-based access rules in *Classification and Retention*.

## Requirements

This functionality has 9 requirements: 4 REQUIRED and 5 RECOMMENDED.

##### req-38: The DMS grants and revokes read, write, delete and share permissions on a File or Container for individual users, groups and service identities. <a href="#req-38" id="req-38"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

A software solution MAY let a grant carry an expiry date. A grant to a named user or group replaces the named share in a viewer or editor role.

***

##### req-39: The DMS applies the permissions of a Container to the items inside it. <a href="#req-39" id="req-39"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-40: The DMS lists which user, group or service identity holds which permission on an item, to a caller with share permission. <a href="#req-40" id="req-40"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-41: The DMS applies the same permissions to an item on every access channel the software solution offers. <a href="#req-41" id="req-41"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: IMMUTABLE · Status: ACCEPTED

Access channels include the API, search results, events, exports, share pages, the web interface, WebDAV and synchronisation clients.

***

##### req-42: The DMS restricts the permissions on an item below those it inherits from its Container. <a href="#req-42" id="req-42"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-43: The DMS gives the same not-found response for an item the caller may not read as for an item that does not exist. <a href="#req-43" id="req-43"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: IMMUTABLE · Status: ACCEPTED

***

##### req-44: The DMS grants permissions by organisational unit and by role. <a href="#req-44" id="req-44"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-45: The DMS applies the permissions of the new Container to a moved item and keeps the permissions granted on the item itself. <a href="#req-45" id="req-45"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-46: The DMS stores a sensitivity classification on each File and Container and returns it with their metadata. <a href="#req-46" id="req-46"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

Constraint: the levels follow govstack-cfr-data#req-13, which asks for at least public, internal and confidential.
