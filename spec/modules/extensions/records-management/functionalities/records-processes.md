---
description: A Records Document in process is edited, reviewed, approved and signed only by the people assigned to each step of a predefined process, in series or in parallel, and is finalized when the last step is completed.
---

# Records Processes

* **Module:** [Records Management (extension)](../introduction.md)
* **Capabilities:** Controlled Processing

## Introduction

Records Processes are the intra-system workflows of the DMS: the steps a Records Document passes through between declaration and finalization. Orchestration across systems and Building Blocks stays with the Workflow Building Block or another process engine.

A process definition is a set of steps, each with an action and an assignee ([req-88](#req-88)), arranged in series, in parallel or both ([req-89](#req-89)). While a step is current, only its assigned editors may change the content ([req-91](#req-91)). Every completed step is recorded ([req-92](#req-92)), a rejection returns the record to an earlier step ([req-93](#req-93)), and the record is finalized when the last step is completed ([req-96](#req-96)).

## Workflows

### A construction permit decision: A edits, B edits, C approves

This workflow continues the construction permit example. Once the application is complete, case officer A declares the draft decision a Records Document in process, which starts the default records process of its document type. Structural engineer B adds the safety conditions in the second step, and head of unit C approves the decision in the third. If C rejects it, the decision returns to B's step; if C approves it, the DMS finalizes it.

```mermaid
sequenceDiagram
  participant A as Case officer A
  participant D as DMS
  participant B as Engineer B
  participant C as Head of unit C
  A->>D: Declare draft decision in process (req-76, req-90)
  A->>D: Edit and complete step 1 (req-91, req-92)
  D-->>B: Step 2 is current (req-94)
  B->>D: Add safety conditions, complete step 2
  D-->>C: Step 3 is current
  alt C rejects
    C->>D: Reject with comment
    D-->>B: Back to step 2 (req-93)
  else C approves
    C->>D: Approve
    D-->>D: Finalize (req-96)
  end
```

## Requirements

This functionality has 19 requirements: 10 REQUIRED and 9 RECOMMENDED.

### req-88

The DMS stores records process definitions as steps, each with an action (edit, review, approve or sign) and an assignee (a user, a group or a role).

Level: **REQUIRED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-89

The DMS runs the steps of a records process in series, in parallel or in a combination of both, as the process definition sets.

Level: **REQUIRED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-90

The DMS starts a records process when a Records Document is declared in process, using the process the caller chooses or the default of its document type or record class.

Level: **REQUIRED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-91

The DMS lets only the editors assigned to the current step change the content of a Records Document in process.

Level: **REQUIRED** · Observability: **OBSERVABLE** · Mutability: **IMMUTABLE** · Status: **ACCEPTED**

### req-92

The DMS makes the next step current only when the current step is completed, and records the step, actor, outcome, comment and UTC timestamp.

Level: **REQUIRED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-93

The DMS returns a Records Document to the earlier step named in its process definition when an approver rejects it.

Level: **REQUIRED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-94

The DMS notifies the assignee of a step when that step becomes current.

Level: **REQUIRED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-95

The DMS returns the process state of a Records Document in process: its process, its current steps and assignees, and its completed steps.

Level: **REQUIRED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-96

The DMS finalizes a Records Document when the last step of its records process is completed.

Level: **REQUIRED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-97

The DMS performs every step of a records process through its API, so that the Workflow BB, a service application or an automated agent can drive it.

Level: **REQUIRED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-98

The DMS saves each edit made in a step as a new Version that names the step and the editor.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-99

The DMS labels each Version as a major or a minor Version.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-100

The DMS lets the members of a group assigned to an edit step edit the Records Document at the same time.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-101

The DMS completes a step assigned to a group either when one member completes it or when all members have completed it, as the process definition sets.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-102

The DMS rejects the deletion of a Records Document in process unless the caller holds records-management permission and supplies a reason, which the DMS records.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-103

The DMS notifies registered subscribers by webhook when a Records Document is declared, moves to another step, is finalized, is amended or is disposed of.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **REPLACEABLE** · Status: **ACCEPTED**

Extends [req-52](../../../core/functionalities/integration-and-events.md#req-52).

Subscriptions to these events are also filtered by document type.

### req-104

The DMS exposes the configuration of document types, permissions and process definitions through its API.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-105

The DMS lets one member of a group claim a step assigned to the group, and removes the step from the task lists of the other members.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**

### req-106

The DMS starts a review of a finalized Records Document at the recurring interval set in its document type.

Level: **RECOMMENDED** · Observability: **OBSERVABLE** · Mutability: **EXTENSIBLE** · Status: **ACCEPTED**
