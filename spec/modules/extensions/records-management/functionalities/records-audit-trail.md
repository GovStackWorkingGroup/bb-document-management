---
description: Every action on a record, including views, approvals and signatures, can be traced to a person, or to an automated agent acting for one, and a time, in a trail that cannot be altered unnoticed.
---

# Records Audit Trail

* **Module:** [Records Management (extension)](../introduction.md)
* **Capabilities:** Accountability

## Introduction

The Records Audit Trail is the strict counterpart of *Collaboration History*. It records reads and downloads as well as changes ([req-124](#req-124)), so that the DMS can show who saw a record, not only who changed it. It distinguishes actions of a person from actions of an automated agent acting for that person ([req-129](#req-129)).

The RECOMMENDED requirements make the trail harder to dispute: protection against alteration ([req-128](#req-128)), no operation without its record ([req-130](#req-130)), a minimum retention ([req-131](#req-131)) and identifiers instead of personal data ([req-132](#req-132)). Security event logging stays with govstack-cfr-security#req-7.

## Requirements

This functionality has 9 requirements: 1 REQUIRED and 8 RECOMMENDED.

##### req-124: The DMS records each create, view, download, update, move, permission change, process step, approval, signature and deletion of a Records Document with the actor and a UTC timestamp. <a href="#req-124" id="req-124"></a>

<mark style="background-color:orange;">**REQUIRED**</mark> · Observability: AUDITABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

Extends govstack-cfr-data#req-9. Conformance evidence a software provider produces: a sample activity log covering each listed action, and the configuration that enables it.

***

##### req-125: The DMS returns the activity history of a Records Document through its API to a caller entitled to see it. <a href="#req-125" id="req-125"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-126: The DMS records the reason for a permission change or a deletion when the caller supplies one. <a href="#req-126" id="req-126"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-127: The DMS exports activity records for a period in a machine-readable format. <a href="#req-127" id="req-127"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-128: The DMS protects the activity trail of Records Documents against alteration, so that any change or deletion of an entry is detectable. <a href="#req-128" id="req-128"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: AUDITABLE · Mutability: IMMUTABLE · Status: ACCEPTED

Conformance evidence a software provider produces: a description of the integrity mechanism, such as hash chaining or write-once storage, and a verification run.

***

##### req-129: The DMS records whether a person performed an action directly or an automated agent performed it on the person's behalf, and which agent. <a href="#req-129" id="req-129"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

***

##### req-130: The DMS refuses an operation on a Records Document when it cannot write the activity record for that operation. <a href="#req-130" id="req-130"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: AUDITABLE · Mutability: IMMUTABLE · Status: ACCEPTED

Conformance evidence a software provider produces: a description of how the operation and its activity record are written together, and a test that shows an operation is refused when logging fails.

***

##### req-131: The DMS keeps activity records for a configured period of at least twelve months. <a href="#req-131" id="req-131"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: AUDITABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

Conformance evidence a software provider produces: the retention configuration of the activity trail.

***

##### req-132: The DMS identifies persons and documents in activity records by identifier, without names or document content. <a href="#req-132" id="req-132"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: AUDITABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

Conformance evidence a software provider produces: the description of the fields of an activity record, and a sample of activity records covering each recorded action.
