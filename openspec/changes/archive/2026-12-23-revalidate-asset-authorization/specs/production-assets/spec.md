# Spec Delta

## ADDED Requirements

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
