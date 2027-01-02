## Why

M11.3 lost the cause of a blocked baseline capture because several failures share one reason. The current operator guidance in docs/release-baseline.md cannot distinguish a tool timeout from access or input errors in that response.

## What Changes

- Give capture and check safe stage and failure categories, including the tool when known. Preserve existing specific blockers, exit semantics and manifest verification.
- Offer a private, explicitly requested diagnostic journal for operation timing and sanitized failure details. Exercise it in the actual synthetic baseline fixture under a separately reviewed test freeze.
- Require deterministic offline failure, redaction and compatibility tests plus a Windows wrapper experiment. Document how to interpret partial evidence.
- Keep the 15-second tool, 90-second Git and 120-second fixture deadlines. No retries, scheduling changes, qualification reruns or release decision.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `release-baseline`: Attribute failed baseline probes safely and preserve diagnostic observations separately from the verified source manifest.

## Impact

Targets scripts/release_baseline.py, baseline test tooling, the reviewed test inventory and its runner pin if affected, and docs/release-baseline.md. Consumers matching the generic reason must handle more specific codes. Existing JSON success fields and manifest identity remain stable. No new dependencies, changes to runtime contracts, Unity work or edits to historical evidence. The incomplete reproduction rule in qualify-release-candidate continues to apply.
