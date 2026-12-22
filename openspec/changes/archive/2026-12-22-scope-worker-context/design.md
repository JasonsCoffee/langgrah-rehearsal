# Design

## Context

See proposal.md and specs/worker-context/spec.md. LocalExecutionServices._context reads all active owners' files plus the spec, profile and rules. _code persists one group context and per-unit byte snapshots. ModelCodingWorkers.code serializes the supplied mapping and requests whole files. prompt_context.context_manifest checks required UTF-8 text hashes. model_workers.parse_patch and the Antigravity CLI schema expect complete text. These are separate boundaries. Reducing the displayed prompt alone would leave other transmissions, replay and write behavior unchecked.

## Goals / Non-Goals

Make a local repair reproducible from an authorized assignment, measured at the transport and verified at the resulting bytes. Preserve M02 disclosure and M03 accounting. Exclude general artifact publication, dependency invalidation, production garbage collection, new paid calls, local AI, semantic search and live game assets. Preserve planning artifacts separately from runtime contracts.

## Decisions

### 1. Rebuild a private projection from versioned sources

Use Python sqlite3 for local metadata, edges and full-text lookup. Accept a host-approved manifest of source IDs, kinds, owners, revision hashes, status, applicability, relationships, access scope and retention tier. Keep accepted sources and each private worktree snapshot separately addressable. Index permitted content only. Execution entries reference approved evidence, never raw accounting or credentials.

Apply changed hashes, removals, supersession and edge/search updates in one transaction. Publish only a complete generation. Check schema and source generation before reads. On loss rebuild from the same authorized sources and compare sorted IDs, hashes, edges and search results. Refuse stale reads on failure. Stable IDs, pinned revisions and applicability outrank text ranking. Restrict candidates before ranking or returning excerpts, counts or audit detail. A directory scan would mix drafts and authoritative sources.

Record facts without model calls. Require evidence, applicability, approval and removal of project identifiers for generalization. Preserve permanent evidence, operational references and historical provenance. Reclaim only proven owned, unreferenced disposable entries under explicit authority after a fresh reference check. Test deletion only inside synthetic private roots. Unknown ownership, unsupported versions or live references block removal.

### 2. Recover assignments and exchanges without transcripts

Persist versioned exchanges outside the index via existing private atomic storage and guards. Bind stable ID, kind, participants, project, run, contract_version and digest, assignment, affected pins, authority, status, response and resolution. Repeating the same event is idempotent. Reject identity conflicts. A proposed clarification cannot alter ownership, budget, acceptance or interface pins. Route such requests to the existing authority boundary. Publication references carry no approval power.

On session replacement rebuild from approved decisions, open checks, required references and current permissions. Recheck disclosure at lookup and dispatch, including destination, candidate and role. Separate test authors, implementers and Judges. Do not transmit author notes or substitute an abridged packet for required independent review evidence. Keep request bodies and source excerpts out of public status. Transcripts would make restart depend on stale authority.

### 3. Select per recipient before serialization

Use adapter-provided symbol identities and byte spans. Keep language syntax and path case rules behind StackAdapter. Use the existing Unity parser and an offline fake. Qualify module, file, enclosing type, signature and revision. Ambiguous or unavailable mandatory symbols stop the assignment. Treat diagnostics as evidence, never file-selection instructions.

Build a per-unit package in the production coding plan. Start with immutable assignment, constraints, applicable criteria, direct interfaces, required references, check list and exact authorized repair diagnostics. The diagnostic justifies the enclosing method on the first repair. Progress from signature to body, component and dependencies only for recorded need. Bind each expansion to its reason, prior package, requested scope, hashes, decision, cost and remaining allowance. Persist before use. Recheck current authority, evidence and budget on replay. No unbounded retrieval loop.

Keep trusted whole-text pins mandatory wherever declared. Track source-byte hashes, ranges and supplied excerpt hashes separately. Never pass an excerpt as a required whole file. If required content cannot fit, stop before reservation with a reason. Apply scope to feedback, manifests, attachments and staged transport files as well as prompt text. Measure the final serialized request including schema and overhead. Keep the existing evidence optimizer separate from mandatory selection.

### 4. Negotiate compact repairs and validate the whole batch

Select an explicitly supported response format before dispatch and bind its version, context digest, base revision and provider configuration into operation identity. Keep full-file responses for authorized legacy jobs and creation. An unsupported compact route waits for an eligible choice. No broad fallback on missing context, parse failure or replay. Preserve prior full-file receipts under their original identity.

For existing text files accept a reason and ordered replacements identified by portable owned path, source SHA-256, half-open byte range, expected old span hash and UTF-8 replacement. Reject duplicate keys, conflicting aliases, ambiguous insertions, overlaps, invalid encoding boundaries and stale bytes. Use the original bytes throughout. Reconstruct in memory in descending offset order. Preserve untouched bytes including BOM and line endings. A fuzzy search could target a repeated method.

Validate stage, all paths, frozen hashes, affected interfaces and complete reconstructed content with the existing ownership, TDD and adapter checks before writing. Recheck all base hashes under the isolated workspace guard. Stage the validated batch in the owned workspace, publish only a complete capture and use the existing effect journal for interruption or failure. Never integrate a partial batch. Require the same blocking compile, affected tests, final checks and review. Keep generated exemptions, per-unit defect classification and contract_version semantics unchanged.

### 5. Measure matched work at the boundary

Keep the 50,000-token Coder ceiling. Use smaller authorized targets, the provider's conservative reservation and existing final review protection. Advisory limits retain explicit consent and actual overrun accounting. Cache only where supported and permitted, keyed by exact content, scope and provider identity. Distinguish unknown telemetry from zero.

Before changing production code, freeze a synthetic baseline at b8c1bb0 with a deterministic offline tokenizer, fixed fixture, tool settings, cache policy, ceilings, equal gate list and repetition count. Use a private offline broad/full control. No live transmission of the unrelated marker. Compare complete serialized inputs and outputs independently, including expansion and retries. Check all scoped transmissions for markers, identical expected bytes, gate outcomes, holds and renewals. Report counts, spread, confounders and any failed attempts. Keep simulated counts distinct from provider usage and monetary savings. Missing or unmatched evidence is inconclusive.

## Risks / Trade-offs

- [Mandatory content defeats the budget] → Report what cannot fit without dropping constraints or increasing limits.
- [Index or session loss] → Rebuild from approved records. Preserve ledger state and refuse ambiguous paid replay.
- [Scope changes after selection] → Recheck permissions and source pins before dispatch and publication.
- [Smaller payload hides defects] → Freeze the negative cases and identical verification obligations before implementation.

## Migration Plan

Version new records and compact schemas additively. Exercise legacy jobs, new scoped work and interrupted recovery offline before enabling any live route. Roll back by pausing affected work and returning to the verified base in isolation. Preserve receipts, commitments and human edits. Do not reinterpret compact operations as new full-file requests.
