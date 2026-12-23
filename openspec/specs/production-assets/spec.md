# production-assets Specification

## Purpose

Help production teams find assets they can reuse, trace the effects of changes and inspect only the previews they need and may access.

## Requirements

### Requirement: Preserve asset identity and lineage
The framework SHALL relate stable project IDs to observed native identities, content and import hashes, provenance, source and export lineage, technical metadata, usage rights, approval state and compatibility in the selected worktree. It MUST reject ambiguous identity and stale evidence.

#### Scenario: Move an asset
- **WHEN** a source is renamed with the same verified native identity and content
- **THEN** the stable ID, lineage and consumer links survive and lookup uses the new location

#### Scenario: Distinguish conflicting observations
- **WHEN** two distinct native assets share bytes or observations conflict over an identity
- **THEN** distinct assets retain separate rights and IDs and an unresolved collision prevents selection without guessing from paths or hashes

#### Scenario: Recover the selected inventory
- **WHEN** a worktree changes or withdraws assets and its derived index is rebuilt from the same current pins
- **THEN** incremental and rebuilt results agree, stale queries cannot select withdrawn content and sibling and accepted inventories stay unchanged

### Requirement: Explain revision impact
The framework SHALL trace affected direct and transitive consumers of a changed or missing dependency, identify the causal revisions and distinguish uncertain dynamic consumers from verified links.

#### Scenario: Replace a shared dependency
- **WHEN** a texture changes under a material used by prefabs, scenes and review references
- **THEN** the impact report identifies each affected consumer and its reason, holds stale selections and preserves unrelated revisions and checks

#### Scenario: Incomplete reference information
- **WHEN** a required input is absent or a dynamic reference cannot be resolved
- **THEN** the report distinguishes missing from uncertain, withholds unproven compatibility and keeps independent eligible choices available

### Requirement: Prefer eligible reuse
The framework SHALL filter candidates by current scope, rights, approval, target compatibility and dependency evidence before ranking reuse ahead of permitted adaptation. Discovery MUST confer no generation, transfer or publication permission.

#### Scenario: Choose among mixed sources
- **WHEN** the inventory includes a compatible model, a separate asset missing a texture and a restricted alternative
- **THEN** the host selects the reusable model by exact revision, identifies the missing texture within disclosure limits and excludes the restricted alternative without generation or external transfer

#### Scenario: No direct match
- **WHEN** only a permitted adaptation is possible or all candidates fail
- **THEN** the host reports the adaptation and required checks or an unmet need with a reason and performs no generation, asset edit or new spending

### Requirement: Retrieve previews progressively
The framework SHALL serve authorized metadata first, then labeled contact sheets, selected detailed previews and native inspection on demand. Only explicitly selected and authorized material may reach a multimodal reviewer.

#### Scenario: Narrow the review
- **WHEN** a user searches the library, requests a sheet and selects one asset for detail and native inspection
- **THEN** search renders nothing, sheet labels identify eligible revisions, only the selection receives deeper inspection and the authorized review packet excludes unrelated bytes

#### Scenario: Recheck disclosure
- **WHEN** a selected preview is cached but rights expire, the recipient changes without permission or required provenance is unverifiable
- **THEN** the operation withholds unauthorized labels and bytes before disclosure and records a safe reason without sending a request

### Requirement: Reuse verified preview results
The framework SHALL reuse intact previews only for matching scoped render inputs, report hits and actual render counts, and invalidate affected results when content, dependencies or rendering conditions change.

#### Scenario: Repeat a library search
- **WHEN** a client repeats the same search and preview requests after reopening the worktree
- **THEN** matching previews require zero additional renders and return the same verified results

#### Scenario: Change a render input
- **WHEN** the camera, content, dependency, import settings or renderer revision changes
- **THEN** only affected previews and sheets require refresh and identical unaffected requests remain cache hits

#### Scenario: Reject damaged output
- **WHEN** preview bytes fail integrity checks or rendering is interrupted
- **THEN** the result is unavailable until successfully regenerated under current authority and existing source and approval records remain intact

### Requirement: Keep asset authorization consistent throughout a request
The host SHALL use one verifiably current authorization decision for all contributing assets, dependencies, uses and recipients of each search, selection, preview or review packet. If authority changes or cannot be verified before an effect or result is committed, the host MUST withhold the affected result, record a safe reason and avoid automatic replay. An unchanged inventory or valid cache entry alone MUST NOT establish authorization.

#### Scenario: Revoke the leading match during ranking
- **WHEN** the host approves reuse of a model and that permission is revoked while it assesses another candidate for adaptation
- **THEN** the current request withholds the stale selection and its identifying reasons, and a fresh request can recommend the permitted alternative without generation

#### Scenario: Revoke an earlier member of a warm sheet
- **WHEN** a sheet is cached and the first member loses permission during the last member's final check without an inventory change
- **THEN** the host returns no labels or bytes for that request, records a denial, performs no additional render and sends nothing

#### Scenario: Change authority during a search or inspection
- **WHEN** permission for an earlier search result or a required dependency changes during metadata retrieval, detail rendering or native inspection
- **THEN** the affected result is withheld even if permission is restored before the operation finishes, and completed work remains accounted for without automatic retry

#### Scenario: Revoke recipient permission before packet return
- **WHEN** the intended recipient becomes ineligible while the host is evaluating a selected review packet
- **THEN** the host withholds the packet, performs no external transfer and records a reason without restricted identifiers or payloads

#### Scenario: Missing or unreliable authority evidence
- **WHEN** current authorization cannot be established at entry or a later decision boundary
- **THEN** the host refuses the affected operation before any further effect or disclosure and cannot fall back to inventory freshness or a prior decision

#### Scenario: Stable authorization and independent work
- **WHEN** authorization remains valid for a new request after another request was denied
- **THEN** eligible work proceeds with the usual pin, recipient and resource checks and unchanged authorized previews remain reusable without rendering again
