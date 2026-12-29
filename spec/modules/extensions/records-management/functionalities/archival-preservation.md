---
description: Records stay authentic and readable for decades, move to an organisational archive when their active use ends, and are handed over to the central archive in a standard package with their context.
---

# Archival Preservation

* **Module:** [Records Management (extension)](../introduction.md)
* **Capabilities:** Long-term Preservation

## Introduction

Archival Preservation covers the DMS's part in an archiving model with three phases: active use, the organisational archive and the central government archive.

Records whose active use has ended move to a restricted organisational archive ([req-119](#req-119)). When the retention schedule says transfer, the DMS produces a transfer package with the records, their metadata, process history and activity trail ([req-118](#req-118)), preferably in the E-ARK SIP format ([req-120](#req-120)), leaving out fields not meant for the archive ([req-121](#req-121)).

Between capture and transfer, the DMS keeps records readable and intact: periodic checksum verification ([req-122](#req-122)) detects corruption, and format reports ([req-123](#req-123)) show which records need migration before their format becomes obsolete. Operating the central archive itself is outside this specification.

## Requirements

This functionality has 6 requirements: 1 REQUIRED and 5 RECOMMENDED.

### req-118

The DMS exports Records Documents with their metadata, process history and activity trail as a transfer package for an archive.

Level: **REQUIRED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-119

The DMS moves finalized Records Documents that are no longer in active use to an organisational archive with restricted access.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-120

The DMS produces transfer packages as E-ARK Submission Information Packages.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **REPLACEABLE** · Status: **ACCEPTED**

Contract: E-ARK Submission Information Package (SIP) Specification

### req-121

The DMS leaves out the metadata fields marked as not for transfer when it produces a transfer package.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-122

The DMS verifies the checksums of finalized Versions at a configured interval and reports every mismatch.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-123

The DMS reports Records Documents stored in a format that an administrator has marked as at risk of obsolescence, with the target format configured for it.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**
