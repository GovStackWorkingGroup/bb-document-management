---
description: Administrations send records to each other in an agreed envelope through the Information Mediator, and register what they receive, instead of exchanging them by email.
---

# Inter-agency Document Exchange

* **Module:** [Records Management (extension)](../introduction.md)
* **Capabilities:** Document Exchange

## Introduction

When one administration processes a document and returns it to another, both keep it as a record. Inter-agency Document Exchange lets the DMS of each send and receive records in an agreed envelope, carried over the Information Mediator Building Block. The envelope names at least the sending and receiving organisation or person.

Both requirements are RECOMMENDED, because no common envelope is specified yet. Administrations that exchange records agree on one.

## Requirements

This functionality has 2 requirements: 0 REQUIRED and 2 RECOMMENDED.

##### req-133: The DMS sends a Records Document with its metadata to another organisation's DMS in an agreed exchange envelope through the Information Mediator BB. <a href="#req-133" id="req-133"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: REPLACEABLE · Status: ACCEPTED

Contract: govstack:spec:bb:information-mediator

Constraint: this specification does not prescribe an envelope. The exchanging organisations agree on one.

***

##### req-134: The DMS receives Records Documents in the agreed exchange envelope and registers each with its sender and receiver. <a href="#req-134" id="req-134"></a>

<mark style="background-color:blue;">**RECOMMENDED**</mark> · Observability: OBSERVABLE · Mutability: REPLACEABLE · Status: ACCEPTED

Contract: govstack:spec:bb:information-mediator
