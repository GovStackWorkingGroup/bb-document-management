---
description: Services, process engines and other Building Blocks act on documents through agreed interfaces and learn when documents change, without polling.
---

# Integration and Events

* **Module:** [File Management (core)](../introduction.md)
* **Capabilities:** Service Integration

## Introduction

The DMS is one component of a larger service system. Two kinds of process logic surround it: intra-system records processes, which run inside the DMS (*Records Processes*), and cross-system orchestration by the Workflow Building Block or another process engine. Events ([req-52](#req-52) to [req-54](#req-54), [req-57](#req-57)) are the bridge to the second kind: a new upload can start a process elsewhere, which then calls the DMS back through its API.

[req-54](#req-54), which is RECOMMENDED, keeps the File name and content out of events, so that a subscriber must still pass Access Control to read a document.

[req-56](#req-56) names a standard interface that many software products already implement, which lowers the cost of integrating an existing software product.

## Requirements

This functionality has 6 requirements: 0 REQUIRED and 6 RECOMMENDED.

##### req-52: The DMS delivers an event to each registered subscriber by webhook when a File is created, given a new Version, renamed, moved, deleted, restored or purged. <a href="#req-52" id="req-52"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: REPLACEABLE · Status: ACCEPTED

Extends govstack-cfr-architecture#req-14.

Constraint: a failed delivery is retried.

Safeguards: [req-54](#req-54) keeps File names and content out of events, and [req-57](#req-57) signs each delivery.

***

##### req-53: The DMS registers event subscriptions, filtered by Container and event kind, through its API. <a href="#req-53" id="req-53"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

The filter by document type is in *Records Processes* ([req-103](../../extensions/records-management/functionalities/records-processes.md#req-103)).

***

##### req-54: The DMS includes the event identifier, event kind, item identifier, Container identifier, actor identifier, timestamp and correlation identifier in each event, and leaves out the File name and content. <a href="#req-54" id="req-54"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-55: The DMS applies configured rules when a File enters a Container; a rule sets a metadata value, adds a tag or moves the File. <a href="#req-55" id="req-55"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-56: The DMS offers access to Containers and Files over WebDAV. <a href="#req-56" id="req-56"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: REPLACEABLE · Status: ACCEPTED

Contract: IETF RFC 4918

Constraint: WebDAV class 1 of IETF RFC 4918.

***

##### req-57: The DMS signs each event delivery so that the subscriber can verify its origin and integrity. <a href="#req-57" id="req-57"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

Condition: applies when the software solution offers events ([req-52](#req-52)).
