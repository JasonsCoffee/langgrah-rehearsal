# Proposal

## Why

M07 Verify found that the observation adapter could accept input mislabeled before receipt creation. Creative review needs evidence tied to the actual execution for TOL-004.

## What Changes

- Require independently captured execution facts before an observation can satisfy verification or creative review.
- Reject mode, output, contents, version and session substitutions, including cases where the submitted bytes and their newly calculated hash agree.
- Retain historical access to prior receipts and approved frames. Never infer current eligibility from a legacy receipt alone.
- Freeze negative controls and verify genuine offline inspection, batch verification, live editing and player observation through the corrected path.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `creative-tools` — Strengthen Bind observations to actual execution at receipt creation and reuse.

## Impact

This M07 correction concerns src/unity_coder/core/creative_tools.py, src/unity_coder/adapters/unity/creative_tools.py, scripts/verify_creative_tools.py, offline tests and docs/creative-tools.md. Existing callers without independent evidence must supply it to issue eligible observations. Keep the original review history, CLI priority, isolation, asset policy and generator budgets unchanged.

Follow docs/implementation-roadmap.md, docs/framework-capabilities.md and TOL-004 in docs/requirements-traceability.md. Verify E3, E4 and H3 only for the observation boundary. Broader media production remains outside this correction. Closure requires rejection of every W1 substitution, successful matching controls and real evidence for all four modes.
