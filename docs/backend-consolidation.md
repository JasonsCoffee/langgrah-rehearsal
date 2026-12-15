# Backend consolidation

The framework owns execution, verification and accounting. The calling host
owns the target profile, worktrees, deployment policy, credentials and run
authorization. A clean framework checkout needs no game repository for tests.

## Sources and boundaries

| Source revision | Retained here |
|---|---|
| `codex/framework-resilience-fixes` at `826b425` | Stage allowances, context manifests, durable feedback, reconciliation and recovery |
| `codex/codex-worker-backend` at `a923b5c` | Model call hooks, Codex client and transport, direct client and reusable evidence functions |
| `codex/lobby-backend-checkpoint` at `048e787` | Checked for shared changes. Deployment policies, launchers, contracts and game fixtures remain in the separate Harness. |

The backend branches share changes. The combined implementation uses the
worker branch's model boundary and the resilience branch's executor. No
historical planning change is imported as an active framework change.

## Composing workers

1. Load the default OpenRouter configuration or inject an approved client for
   each role. Give each client its own `ModelCalls(client, budget, run_id)`
   over the same durable ledger. Use distinct models for coder and judge.
   The [Codex transport](codex-worker-backend.md) refuses hard-cap mode.
   Dispatch accounting requires explicit authorization and can exceed a claim.
2. Pass both calls to `ModelCodingWorkers`. Set `token_budgets` to a
   `StageTokenBudgets` instance or set one uniform `max_output_tokens`.
   The defaults allocate 65,536 tokens per coding call and 32,768 per review.
   A smaller run budget needs smaller allocations. No allocation resets the ledger.
3. Supply trusted `context_requirements` keyed by unit, then by portable
   repository path, with SHA-256 of the exact UTF-8 text. Mismatches stop the
   call before reservation. The [resilience rules](runtime-resilience.md)
   govern uncertain usage, recovery grants and feedback after restart.

The [Antigravity coder](antigravity-coder.md) supports Gemini 4 Neon Medium
through the signed-in CLI and reports remaining quota for both windows.

For an explicitly approved direct coder, `direct_deepseek_client.load_direct_config`
reads a separate local coder profile. Pass the returned key and configured cap
to `DirectDeepSeekClient` with a private state directory. The client pins its
endpoint, Flash model family and low effort. Use a separate instance with
`purpose="context_optimizer"` for authorized selection. No API check,
configuration edit or failed request automatically switches providers.

## Optional review evidence

Use `evidence_packet.make_packet` with approved sources and host-supplied
dependencies. Exclude private data before creating the packet. Keep the
state directory outside worker access because it contains exact source text.
`ContextOptimizer.run` packs deterministically by default. Paid selection
requires a qualified policy and `CachedSelectionCalls` backed by accounted
calls. Scope the cache and policy to the authorized run and backend identity.
Unknown usage blocks delivery and replay. Byte reductions are estimates of
context savings and establish no monetary saving.

Pass the result as `delivery` to `judge_context_adapter.review`. The adapter
reconstructs the payload from the packet and validates source ranges before
sending. A trusted send callback must account for each operation separately,
including expanded and canonical requests. The maximum is three calls.
The default graph does not opt into this additional review path.

## Unity host migration

The portable Editor assembly requires the Unity test runners and a compatible
Newtonsoft.Json reference. The host registers `FrameworkVerifyCapabilities`
to return `UnityCoderVerifier.Capabilities()` and `FrameworkVerify` to call
`UnityCoderVerifier.Begin(ticket)` on the Editor thread. Preserve the bridge
response envelope and ticket files described in [adapters.md](adapters.md).
The runner alone does not register an HTTP command.

The separate Monopoly-Harness repository at `03c53cc` preserves the original
command wrappers and visual demo in `tools/legacy-unity/` and host policies
in `openspec/history/host-policies/`. Earlier handoff and evidence paths refer
to their historical revisions. Do not install both verifier copies in one host.
No framework runtime path resolves a sibling checkout.
