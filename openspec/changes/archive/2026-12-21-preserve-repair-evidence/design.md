# Design

## Context

See proposal.md and specs/repair-evidence/spec.md. The verifier persists results before repair, but core/local_executor.py reduces feedback to gate and test names. The coding plan snapshots that shared string. A richer Judge prompt alone cannot fix the outgoing Coder request. The adapter transport and core/evidence.py also omit structured coordinates. StageTokenBudgets checks initial affordability while later dispatches compete for the same remaining resources.

## Goals / Non-Goals

**Goals** include reconstructible evidence, scoped delivery, economical independent review and measurable convergence through the production execution path. Verify with deterministic offline workers and transport spies.

**Non-Goals** include changing the Architect contract layout, general scheduling, automatic paid replacements, new providers, live media pipelines and release. OpenSpec stores planning evidence only. All paths below start under src/unity_coder unless otherwise indicated.

## Decisions

### 1. Capture evidence at the source (C1, C2)

Extend core/evidence.py and verification serialization with optional structured locations and revision-bound evidence references. Decode supplied coordinates in adapters/unity/transport.py behind StackAdapter. Preserve the original message, including punctuation and line breaks. Keep path comparison under adapter rules and accept only confined relative locations. Resolve excerpts from the identified candidate with a content digest. For synthetic captures use region coordinates and image identity, for motion use time bounds, timebase and source identity. Include reproduction state. Guessing locations from prose makes replay unreliable.

Keep immutable originals in private run storage using guarded atomic writes. Save a versioned finding record containing the fields in the first requirement. Generate stable issue IDs from run, requirement, gate and verified defect identity, distinguishing multiple defects at one location. Link revision-specific occurrences to the issue by candidate, input hashes, operation and original evidence. Use explicit prior links for confirmed recurrences when signatures change. Treat uncertain matches as unresolved. Store dispositions as history. Hashing the entire prompt would split one issue when wording changes.

### 2. Build the request per recipient (C1–C3)

In core/local_executor.py persist finding references before scheduling, snapshot them per unit and reload them during reconciliation. Cover preparation rejection, baseline setup, failed integrated verification, final findings and authenticated human feedback. Keep expected Red, provisional checks and operational interruptions out of implementation charges. Preserve original test links, changed outputs and related units. Independent classification resolves ambiguity. Keep defect_class per participant in the dossier. Contract rework preserves compatible work and routes through the Architect. Test authors alone receive preparation feedback before freeze. Never widen ownership or generated-file exemptions.

Resolve the smallest authorized originals and reproduction and recheck instructions into deterministic feedback at the existing core/coding_workers.py boundary. Check the final serialized bytes via core/model_calls.py and production authority. Recheck actual destination, rights and hashes on restart. Omit denied optional material and record opaque references. Missing mandatory material blocks before reservation. No raw private log, worker rationale or credential enters reviewer input or public evidence. Compare decoded outgoing values against independently frozen originals, including escaping and non-ASCII content. A checkpoint-only assertion misses serialization loss.

### 3. Plan review against available capacity (JDG-001, C4)

Record gate, risk, evidence readiness, mandatory status, affected units, independence constraints, recipient permissions and selection reason. Cover design and contract readiness, test preparation, specialist and integrated review where applicable. Keep required ordering and full-suite final review. Group compatible questions only within the same candidate, policy, gate timing and authorized evidence set. Require a complete keyed answer per question. Reject omissions, duplicate answers and unauthorized expansion. Reuse exact completed receipts only. A standing panel costs more and discloses more material.

Protect final Judge calls and conservative input including framing and output within existing limits. Extend the existing budget admission path in core/budget.py and core/model_calls.py with persisted capacity checks against trusted host call limits and current reservations. Serialize competing checks and reservations under the ledger guard. Bind final use to the authorized final operation and convert protection to its reservation once. Keep protection separate from actual charges. Reassess after changed inputs and repairs. If bounds cannot be established or funded, stop and report the shortfall. Keep unknown charges held, avoid nested authority and ledger locks and preserve D-28 and D-30 through D-32. D-33 grants no authority.

### 4. Converge without suppressing regressions (JDG-003, JDG-004, C3, C4)

Use core/final_review.py to validate distinct issue identities even within one unit. Keep legacy receipt readers. Aggregate by unit for a single retry evaluation per failed verification. Preserve evidence links for every issue. First review covers all mapped obligations. Focus subsequent questions on open issues, changes, regressions and blocked checks while retaining mandatory task coverage and fresh verification. Close only on recorded recheck. A repeated observation adds history without replaying an effect. A genuine new failure can block regardless of age. Preferences remain advisory.

Keep core/loop_control.py authoritative for immediate stall escalation, Green restoration on refactor failure, first regression rollback and bounded retry, second regression and exhaustion. Record credible disputes and authorize a separate independent opinion only when justified and affordable. Escalate unresolved technical disagreements to the Architect and creative or scope decisions to the human. Judges cannot approve delivery.

## Risks / Trade-offs

- [Old records lack fields] → Preserve read access. Require fresh evidence for unverifiable repairs.
- [Payload size exceeds budget] → Remove optional context first. Never truncate mandatory originals silently.
- [False green from private state] → Freeze maintainer-owned transport and restart cases before implementation. Verify the final request, access audit, call counts and ledger against separate expectations.
- [Scope drift] → Keep verification blocking, contract_version as sole cycle and the earlier human decision tied to its original candidate.

## Migration Plan

Read earlier four-field violations and legacy review receipts without rewriting stored bytes. Enable versioned records for new operations. Resume only when provenance, grant and charge identities match. Test old, corrupt and future formats on copies. Roll back in an isolated checkout at 7021ead after quiescing dispatch and reconciling effects. Retain all receipts, holds, revocations and findings. Older software may inspect compatible history only.
