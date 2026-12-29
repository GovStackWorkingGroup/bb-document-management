# Terminology

## document management system

software that implements the Document Management Building Block

* Abbreviation: DMS
* Note 1 to entry: In every requirement, "the DMS" is the Building Block software that is assessed for conformance.

## Document

unit of recorded information held in the DMS as structured metadata with zero, one or more Files attached

* Note 1 to entry: A Document can consist of metadata fields alone.
* Note 2 to entry: Only the capitalised term has this meaning. The File Management core manages Files and Containers; Documents enter with the Records Management extension. In lowercase, "document" has its everyday sense and includes a File.
* Related terms: [File](#file)

## File

digital object stored as one unit, made of content and metadata

* Note 1 to entry: Examples are a PDF and an office file.

## Static File

File outside any regulated process and not edited collaboratively, which is stored, retrieved and replaced as a whole

* Note 1 to entry: A Static File can be opened for co-editing without making a copy. It then becomes a Working Document under the same identifier.
* Related terms: [Working Document](#working-document)

## Working Document

Document still being created or revised, editable by several users at once without a mandatory process

* Note 1 to entry: A Working Document is not an official source of truth.
* Note 2 to entry: A Working Document is either created as one or is a Static File opened for co-editing, without a copy.
* Related terms: [Static File](#static-file)

## Records Document

Document created, received or maintained as evidence of an activity, decision or transaction, in pursuit of legal obligations or in the transaction of business

* Note 1 to entry: Adapted from the definition of "records" by naming the Document as the thing created, received or maintained, and by saying what it is evidence of.
* Note 2 to entry: It is created and changed only along a predefined process, and each Version captured during that process is part of its evidence.
* Note 3 to entry: After finalization the content of a Version is never altered; later changes are added as new, traceable Versions through an amendment process.
* Note 4 to entry: "record" is used in the sense of ISO 15489-1, not of ISO 9001 (where records are retained information that no longer changes).
* Source: ISO 15489-1:2016, 3.14, modified

## in process

state of a Records Document while its records process runs

* Note 1 to entry: Only the editors assigned to the current step may change a Records Document in process.
* Related terms: [records process](#records-process), [finalized](#finalized)

## finalized

state of a Records Document whose records process is complete and whose Versions are fixed

* Note 1 to entry: A Records Document can also be declared finalized directly, without a records process.
* Note 2 to entry: Only an amendment process can add a new Version to a finalized Records Document.
* Related terms: [in process](#in-process), [amendment process](#amendment-process)

## declaration

act that turns a Static File or a Working Document into a Records Document, either in process or directly finalized

## records process

predefined set of steps a Records Document passes through, in series, in parallel or both

* Note 1 to entry: Each step has an action (edit, review, approve or sign) and an assignee (a user, a group or a role).
* Related terms: [process step](#process-step)

## process step

part of a records process that stays current until its assignee completes, approves or rejects it

* Related terms: [records process](#records-process)

## finalization

completion of a records process, which moves the Records Document from in process to finalized

## amendment process

predefined records process that adds a new Version to a finalized Records Document while keeping earlier Versions unchanged and retrievable

## document type

configured kind of Document with its own typed metadata fields, mandatory fields and default records process

* Note 1 to entry: An example is "construction permit decision".

## Container

grouping of Documents and Files through which they are organised and permissions are inherited

* Note 1 to entry: Examples are a folder, a team space and a case file. Not to be confused with a software container.

## Version

stored state of the content of a Document or File

* Note 1 to entry: Replacing content creates a new Version under the same identifier.

## system metadata

metadata the DMS maintains itself, such as identifier, size, media type and timestamps

## custom metadata

metadata a user or service application attaches, such as an application number or a document category

## Share

grant of access to a Document, File or Container for a user, a group or the holder of a link, with a role and an optional expiry

## item

File or Container

## caller

principal that calls the Service API under its own identity

* Note 1 to entry: A caller is a user, a service application or an automated agent.

## user

person with an account that the DMS knows

* Note 1 to entry: Narrowed from "individual accessing a specific application or set of services" to a person with an account, to tell a user apart from a recipient.
* Source: GovStack Common Terminology 2.2, User, modified
* Related terms: [recipient](#recipient)

## recipient

person who holds a link to a File or Container and needs no account to use it

* Related terms: [user](#user)

## manager

user who administers a Container for the organisational unit or group it is assigned to

* Note 1 to entry: A manager grants and revokes permissions on the Container and restores, protects and purges its contents.

## share permission

permission to grant and revoke permissions on an item and to create Shares for it

## expiry period

period configured for a Container, counted from the creation of a File, after which the DMS deletes the File automatically

* Note 1 to entry: It serves data minimisation. It is not the retention period of a retention schedule, which says how long a Records Document must be kept.
* Related terms: [retention schedule](#retention-schedule)

## classification scheme

hierarchy of record classes that sets retention, access rules and the default records process for the Records Documents in each class

* Note 1 to entry: Also called a file plan.

## records aggregation

group of Records Documents managed as one unit, such as a case file, whose closure can start a retention period

## retention schedule

rule attached to a record class that sets the retention period, its trigger event and the disposition action

## legal hold

suspension of disposition for specified Records Documents, for example during litigation

## disposition

action on a Records Document at the end of its retention period, which is destruction, transfer to an archive, or review

## organisational archive

area of the DMS with restricted access that holds finalized Records Documents no longer in active use, before their transfer to a central government archive

## transfer package

package of Records Documents with their metadata, process history and activity trail, produced for transfer to an archive

* Note 1 to entry: Adapted from the Submission Information Package by naming what the package holds in this Building Block.
* Source: ISO 14721:2012, Submission Information Package, modified

## automated agent

software that calls the DMS on behalf of a person and with that person's permissions

* Note 1 to entry: An example is an AI assistant.

## data subject

living person whom personal data in a Document is about

* Note 1 to entry: Adapted by naming the Document as the place where the personal data is, and by leaving out the person's agreement to its use, which the Consent Building Block covers.
* Note 2 to entry: A data subject is not necessarily the uploader or owner of the Document.
* Source: GovStack Common Terminology 2.1, Individual (Data Subject), modified

## service application

front end or back end of a government service that uses the DMS through its API

* Note 1 to entry: An example is a construction permit portal.

## module

core, or one extension, of this specification

* Note 1 to entry: Adapted by limiting it to this specification, which has three modules: the File Management core and two extensions, Working Document Collaboration and Records Management.
* Source: govstack:spec, modified
* Related terms: [core](#core), [extension](#extension)

## core

module every conformant software solution meets

* Note 1 to entry: Adapted by naming the module instead of its functionalities. In this specification the core is File Management.
* Source: govstack:spec, modified
* Related terms: [module](#module), [extension](#extension)

## extension

module a software solution may claim in addition to the core

* Note 1 to entry: Adapted by naming the module instead of its functionalities. In this specification the extensions are Working Document Collaboration and Records Management.
* Note 2 to entry: A software solution that claims an extension meets every REQUIRED requirement of it. An extension does not repeat the core.
* Source: govstack:spec, modified
* Related terms: [module](#module), [core](#core)
