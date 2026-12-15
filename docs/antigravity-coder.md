# Antigravity coder

The trusted host may select the subscription-backed Gemini 4 Neon Medium
coder explicitly. The default HTTP loader and independent judge are unchanged.
Keep the CLI outside worker project directories. Sign in interactively with
the account intended for this work. Verify its plan and quota before granting
dispatch authority. Use a trusted CLI installation with no unreviewed hooks,
plugins, custom agents or API billing overrides.

## Check quota without generating code

From the framework checkout with locked dependencies installed, run

```powershell
uv run --frozen python -m unity_coder.antigravity_usage
uv run --frozen python -m unity_coder.antigravity_usage --json
```

The report uses the Gemini Models group in `agy usage --json`. It reads the
five-hour and weekly remaining fractions independently. Percentages are
rounded to two decimals. Reset and observation times are UTC. The figures
cover the shared account pool, so other sessions can change them. A budget
ledger tracks local token commitments separately.

## Compose a worker

Use the same state root and run ID as the existing ledger. Supply the trusted
host's authorization function, verified CLI location and finite call limit.
For example, in a host that has already loaded the contract, ledger and judge,

```python
from unity_coder.core.antigravity import AntigravityCoder
from unity_coder.core.coding_workers import ModelCodingWorkers
from unity_coder.core.model_calls import ModelCalls

client = AntigravityCoder(
    ledger.root, run_id, executable=verified_cli, max_calls=approved_limit,
    authorize=approval_store.permits_dispatch_accounting,
)
coder = ModelCalls(client, ledger, run_id)
workers = ModelCodingWorkers(contract, coder, judge_calls, token_budgets=stage_budgets)
```

The approval function receives `client.policy_sha256` and must return True only
for a previously authorized policy. The digest binds run, model, CLI selector,
settings, patch schema, accounting mode, framing allowance, deadline and call
limit. Keep the approval store outside worker control. Authorize only the
specific deployment and account. The executable selector alone cannot prove
the installed binary or signed-in identity. Bound concurrent coding units
in the host. The persistent call limit applies to all operations in the run.

The CLI has no verified hard per-request cap. Use this client only when the
owner accepts dispatch accounting. Reserve UTF-8 prompt bytes plus 16,384
tokens for framing and the requested stage output. A completed overrun is
charged and rejected. Thinking and cached token counts are breakdowns.
Adding them again would inflate usage. A timeout or unverified usage retains
the reservation. Reconcile with the original operation before recovery.

## Delivery and failures

Each new call checks both quota windows before reservation. Exhausted or
unavailable quota stops the call. Cached responses bypass quota reads.
The worker starts a fresh process in an empty temporary folder with a
single JSON input event. Session settings disable AI credit overages and
deny file, command, URL and MCP actions. Any reported tool step, unexpected
model, unsafe permission mode or invalid response rejects delivery. The
existing patch parser checks file ownership. CLI permissions alone do not
provide OS isolation. Keep trusted repository writes on the host.

With CLI 1.5.30, one streamed prompt can produce a second internal turn
for schema formatting. The single final result must contain a structured
patch. In this two-turn case both serialized copies must decode to that
same patch, with one terminal finish step and no tool activity. Conflicting
copies or unexpected turns stop the operation. Charge cumulative usage once.

Claims and usage receipts live below the private state root at
`.agent/runs/<run-id>/antigravity/`. For an attempted dispatch, read
`client.usage_report(operation_id)` or use

```powershell
uv run --frozen python -m unity_coder.antigravity_usage --receipt '<usage-receipt.json>'
```

Receipt filenames use the SHA-256 of the UTF-8 operation ID. A missing
post-call reading is recorded as null and displayed as unavailable. It
never causes a repeat dispatch. The receipt is separate from the durable
model response and contains no source, prompt, generated patch or credentials.
Use the ledger and model call record to establish completion.

See Google's [headless protocol](https://antigravity.google/docs/cli/headless/),
[quota command](https://antigravity.google/docs/cli/commands/usage/) and
[session settings](https://antigravity.google/docs/settings/).
