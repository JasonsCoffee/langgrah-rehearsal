# Optional Codex workers (D-32)

A trusted host supplies a CodexModelClient to ModelCalls for each selected
role. Give each role a distinct model and fresh worker directory without
trusted state. ModelCodingWorkers enforces model separation and role labels.
The default configuration loader continues to select OpenRouter.

## Budget and identity

CodexPolicy defaults to require_hard_caps. This implementation cannot verify
a hard per-request cap, so that mode refuses dispatch before reservation.
Dispatch accounting requires an explicit authorization callback for the policy
digest, an authorization reference and a finite claim limit. It can overshoot
a reservation. The host must approve this tradeoff separately. Changing model,
role, effort, policy or operation input cannot reuse a paid-call identity.
The transport uses provider-controlled temperature. No automatic fallback
or conversion of existing HTTP receipts occurs.

## Transport

CodexStdioExchange requests a fresh read-only session and disables worker
tools. The host checks the effective model, provider, sandbox and worker
directory. Unexpected tool activity, rerouting, incomplete output, missing
usage or a deadline ends the call. Staged context requires acknowledgements
and a cumulative usage receipt for the same thread. The default RPC deadline
is 180 seconds. Raising it requires explicit transport and session limits,
each bounded to 600 seconds. A submitted call without reliable usage keeps
its reservation until reconciliation.

Only the host may apply a proposal. Ownership, independent review, frozen
tests and authenticated acceptance continue to apply. Transport regression
tests use simulated exchanges. Before enabling a real host, verify its
installed protocol and obtain the applicable budget and model authorization.
