---
description: Documents carry the context a service needs, such as the case they belong to or the person they concern, and officials and services find them again by that context, by their content or by the person concerned.
---

# Metadata and Search

* **Module:** [File Management (core)](../introduction.md)
* **Capabilities:** Document Capture, Document Findability, Access Protection

## Introduction

Metadata gives a document its context. The DMS keeps a fixed set of system metadata for every File ([req-23](#req-23)) and lets services attach their own key-value pairs ([req-24](#req-24)), such as an application number.

Data subject identifiers ([req-31](#req-31)) tie documents to the people they concern, who are not necessarily their uploaders or owners. One query then answers a data subject access request ([req-36](#req-36)), and the same link supports erasure requests ([req-9](file-storage.md#req-9), in *File Storage*).

Proposals for metadata ([req-33](#req-33)) may come from automated analysis, including AI models. A proposal is stored only when a caller accepts it. [req-34](#req-34), which is RECOMMENDED, keeps content inside the deployment unless an administrator enables an outside service. Proposals for document types are in *Records Capture* ([req-79](../../extensions/records-management/functionalities/records-capture.md#req-79)).

## Requirements

This functionality has 15 requirements: 3 REQUIRED and 12 RECOMMENDED.

##### req-23: The DMS returns for each File its identifier, name, parent Container, media type, size in bytes, creator, creation time, last modification time and current Version number. <a href="#req-23" id="req-23"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-24: The DMS stores, changes and removes custom metadata as key-value pairs with string values on a File, and returns them with it. <a href="#req-24" id="req-24"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

Typed values come with a metadata schema ([req-28](#req-28)).

***

##### req-25: The DMS returns the Files and Containers whose name or system metadata match a query. <a href="#req-25" id="req-25"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

Constraint: a query supports at least an exact match per field, a substring match on the name, ranges on times and size, and paged results.

***

##### req-26: The DMS returns the Files that match a query on custom metadata values. <a href="#req-26" id="req-26"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-27: The DMS assigns tags from a managed vocabulary and filters items by tag. <a href="#req-27" id="req-27"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-28: The DMS validates custom metadata against a configured schema with typed and mandatory fields. <a href="#req-28" id="req-28"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

Extends govstack-cfr-data#req-5. In the Records Management extension, document types with typed and mandatory fields are REQUIRED ([req-78](../../extensions/records-management/functionalities/records-capture.md#req-78)).

***

##### req-29: The DMS searches the text content of Files. <a href="#req-29" id="req-29"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

The software provider declares the languages and scripts the search supports.

A software solution MAY also search the Files inside compressed archives, such as ZIP files.

***

##### req-30: The DMS records the authenticated calling service and the correlation identifier of each upload as system metadata that callers cannot change. <a href="#req-30" id="req-30"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: IMMUTABLE · Status: ACCEPTED

Extends govstack-cfr-data#req-9.

***

##### req-31: The DMS records one or more data subject identifiers, each with its scheme, on a File. <a href="#req-31" id="req-31"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

The scheme names the kind of identifier, such as a national identity number or a reference of the service application.

***

##### req-32: The DMS returns the metadata of an item mapped to the Dublin Core elements. <a href="#req-32" id="req-32"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: AUDITABLE · Mutability: REPLACEABLE · Status: ACCEPTED

Contract: ISO 15836-1:2017

Conformance evidence a software provider produces: the table that maps the metadata fields of the DMS to the Dublin Core elements.

***

##### req-33: The DMS returns metadata values extracted from the content of an uploaded File as proposals marked with their origin, and stores a proposal as metadata only when a caller accepts it. <a href="#req-33" id="req-33"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

The origin names the analysis that produced the proposal, such as an extraction rule or a model.

Safeguard: [req-34](#req-34) keeps the content inside the deployment during the analysis.

***

##### req-34: The DMS processes document content without sending it to a service outside the deployment unless an administrator enables that service. <a href="#req-34" id="req-34"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: AUDITABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

Condition: applies when the software solution analyses document content.

Conformance evidence a software provider produces: the architecture description of the components that analyse content, with their network destinations, and the configuration through which an administrator enables or disables external services.

***

##### req-35: The DMS searches text that it extracts by optical character recognition from scanned images and PDF files. <a href="#req-35" id="req-35"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

The software provider declares the languages and scripts the recognition supports.

***

##### req-36: The DMS lists all Files linked to a data subject for a caller holding the data subject permission. <a href="#req-36" id="req-36"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

Supports data subject access requests: one query returns every File that concerns a person, across Containers and cases.

Constraint: the data subject permission is separate from read permission.

The query is logged as an access decision under govstack-cfr-security#req-3.

***

##### req-37: The DMS returns a SHA-256 digest of the content of each Version. <a href="#req-37" id="req-37"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: REPLACEABLE · Status: ACCEPTED

A service application can verify an upload and later show that the content is unchanged. [req-85](../../extensions/records-management/functionalities/records-capture.md#req-85) adds verification on request for finalized Versions.
