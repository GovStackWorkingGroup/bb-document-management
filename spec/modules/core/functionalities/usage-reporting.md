---
description: Administrators and auditors see how the document stock develops and where access was refused, so that capacity, housekeeping and security issues are noticed early.
---

# Usage Reporting

* **Module:** [File Management (core)](../introduction.md)
* **Capabilities:** Accountability

## Introduction

Usage Reporting gives administrators figures on how the document stock develops and where access was refused. Two related lists are covered elsewhere: all Files about one person ([req-36](metadata-and-search.md#req-36)) and the records due for review ([req-112](../../extensions/records-management/functionalities/classification-and-retention.md#req-112)).

Technical monitoring of the running service, such as response times and availability, is inherited from the cross-functional requirements and is not restated.

## Requirements

This functionality has 4 requirements: 0 REQUIRED and 4 RECOMMENDED.

##### The DMS reports the storage used per Container and in total. <a href="#req-58" id="req-58"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · req-58 · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

The figures count current Versions, earlier Versions and deleted Files that are still restorable.

##### The DMS reports the number of items created, changed and deleted per day for a requested period. <a href="#req-59" id="req-59"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · req-59 · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

##### The DMS summarises refused access attempts per period, by user and by item, for a caller holding an audit permission. <a href="#req-60" id="req-60"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · req-60 · Observability: OBSERVABLE · Mutability: EXTENSIBLE · Status: ACCEPTED

##### The DMS exports its reports in CSV and JSON. <a href="#req-61" id="req-61"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · req-61 · Observability: OBSERVABLE · Mutability: REPLACEABLE · Status: ACCEPTED
