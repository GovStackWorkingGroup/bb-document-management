---
description: Each record belongs to a class of the organisation's classification scheme, which sets who may see it and how long it is kept, and records are destroyed or transferred only after an authorised decision.
---

# Classification and Retention

* **Module:** [Records Management (extension)](../introduction.md)
* **Capabilities:** Retention and Disposition, Access Protection

## Introduction

Classification ties each record to a class of the organisation's file plan ([req-107](#req-107)). The class carries the access rules ([req-108](#req-108)) and the retention schedule: the retention period, the event that starts it and the action at its end ([req-109](#req-109)). A records aggregation, such as a case file, groups records whose retention starts together when the aggregation closes ([req-110](#req-110)).

Nothing leaves the regime silently. A finalized record cannot be deleted outside an approved disposition ([req-111](#req-111)); records due for disposition are listed for review ([req-112](#req-112)); every disposition action needs an authorised approval ([req-113](#req-113)). A legal hold suspends disposition ([req-115](#req-115)), and a disposition record remains after destruction ([req-116](#req-116)).

Transfer to an archive, which is one possible disposition action, is described in *Archival Preservation*.

## Workflows

### A closed construction permit case is kept, reviewed and destroyed

This workflow continues the construction permit example. When the permit office closes the case of an application, the permit portal tells the DMS through its API. The closure is the trigger event that starts the retention period of the case file, as set by its record class. When the period has passed, the DMS lists the records for review, and destroys them only after a records manager approves it, keeping a disposition record as proof.

```mermaid
sequenceDiagram
  participant S as Service application
  participant D as DMS
  participant M as Records manager
  S->>D: Case 2026-0412 closed (req-114)
  D-->>D: Start retention period of the case file (req-109, req-110)
  Note over D: Retention period passes
  D-->>M: Records due for review (req-112)
  M->>D: Approve destruction (req-113)
  D-->>D: Destroy, keep disposition record (req-116)
```

## Requirements

This functionality has 11 requirements: 7 REQUIRED and 4 RECOMMENDED.

##### req-107: The DMS assigns each Records Document, in process or finalized, to one class of a hierarchical classification scheme. <a href="#req-107" id="req-107"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

The scheme follows local legal requirements and may have several levels, for example function, activity, record series and file.

***

##### req-108: The DMS applies the access rules defined on a class to every Records Document in that class. <a href="#req-108" id="req-108"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-109: The DMS applies to each Records Document the retention period, trigger event and disposition action of its class. <a href="#req-109" id="req-109"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-110: The DMS groups Records Documents into a records aggregation and rejects additions to the aggregation once it is closed. <a href="#req-110" id="req-110"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-111: The DMS rejects the deletion of a finalized Records Document other than through an approved disposition. <a href="#req-111" id="req-111"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: IMMUTABLE · Status: ACCEPTED

***

##### req-112: The DMS lists the Records Documents whose retention period has ended, for review. <a href="#req-112" id="req-112"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-113: The DMS performs a disposition action only after an authorised user approves it. <a href="#req-113" id="req-113"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: OBSERVABLE · Mutability: IMMUTABLE · Status: ACCEPTED

***

##### req-114: The DMS starts a retention period when it receives the trigger event through its API, such as the closure of a case. <a href="#req-114" id="req-114"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-115: The DMS places and lifts a legal hold on Records Documents and suspends their disposition while the hold applies. <a href="#req-115" id="req-115"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-116: The DMS keeps a disposition record with identifier, class, title, action, approver and date after destroying a Records Document. <a href="#req-116" id="req-116"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-117: The DMS destroys a Records Document only after two different authorised users approve the destruction. <a href="#req-117" id="req-117"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED
