# Complete framework test runs

Use ordinary serial pytest for development or recovery. This optional M11
study measures a full run on a provisioned Asus Windows host. It grants
no release or target authority. The qualification protocol remains separate.

## Before a run

Use the framework checkout, its own locked Python 3.12 environment and
the offline setup in [QUICKSTART](../QUICKSTART.md). Keep the same Git,
Python, plugins, source bytes, machine power settings and workload. Use a
credential-free session with external traffic disabled, loopback available
and no concurrent installations or competing jobs. Tool flags alone do
not prove network isolation. Clear inherited pytest selection options,
plugin injection and Python path overrides before invocation.

Choose a new short private parent directory outside the checkout for
each study. In PowerShell set `$study` to its existing resolved path.
Use a Windows parent of at most 27 characters with one-letter output
names. Longer paths can exceed legacy limits on nested authority records.
The reference and benchmark may use different short private parents.
Leave enough space for three
full sets of test worktrees. Each output directory must be new except
when reopening evidence. Never pass an existing pytest base directory.

## Run and compare

From the repository root, check each exit before continuing.

```powershell
uv run --offline --no-sync python scripts/run_framework_tests.py --serial --output "$study/s"
uv run --offline --no-sync python scripts/run_framework_tests.py --pair --reference "$study/s" --output "$study/b"
uv run --offline --no-sync python scripts/run_framework_tests.py --review --reference "$study/s" --output "$study/b"
```

For one diagnostic run use `--reference "$study/s" --output "$study/d"`
without a mode flag. A normal serial run without this tooling remains
available via `uv run --offline --no-sync pytest -q`. For a quick smoke test
of the tooling itself use `uv run --offline --no-sync pytest -q tests/test_framework_test_execution.py`.
Its miniature projects deliberately fail, crash and time out in child processes.

The reference runs unfiltered pytest and records exact parameterized IDs
and all three phases. The M11 inventory binds 249 original files and the
ID sets of 210 modules on 8a2a07f. Drift requires review and a new
freeze. Additional modules enter the full run automatically and run
exclusively. The measured cost table allows 192 reviewed modules to
overlap across six processes. Each has its own temporary directories
and caches. Tests use real local Git and storage. On supported Windows
installs the command checks the bundled native Git entry point against
its launcher before selecting it in the child environment.

Each timed attempt includes the uv launch, fresh discovery, exclusive
group, concurrent groups, phase verification, reporting and exit. The
reference, provisioning and independent review are outside the timed
interval. Both runs must pass and each elapsed_ns must be at or below
1200000000000 (20 minutes). New attempts use asus-20m-v2. Historical
unversioned records keep the original strict 15-minute verdict. Use
their pinned checkout for review. No rounding, averaging, result reuse or manual merging.

## Cancellation readiness checks

The successor freeze keeps the original 210 module ID sets. Of the 249
historical input paths, only the observation fixture's bytes change.
The new regression module and helper bring the file inventory to 251.
Both test modules run exclusively. Keep the earlier checkout and manifest
together when inspecting historical attempts. A changed fixture, helper
or runner pin requires fresh review and a fresh full reference before
optimized execution.

Run these checks in the provisioned offline environment with short
private scratch. They require real local Git and no Unity or provider.

```powershell
uv run --offline --no-sync pytest -q tests/test_cancellation_readiness.py tests/test_production_observation_cancel.py
uv run --offline --no-sync pytest -q tests/test_cancellation_readiness.py tests/test_production_observation_cancel.py tests/test_framework_test_execution.py tests/test_framework_test_budget.py
```

The first command exercises focused readiness and failure controls.
The second also checks runner integrity and budget accounting. Neither
command grants release qualification or replaces the timed Asus pair.

The coding test waits for both distinct green callbacks. Verification
and heartbeat each wait for the verifier. Readiness has 30 seconds from
submission, each callback may park for 45 seconds, and completion has
30 seconds after release. Heartbeat sampling still has three seconds
after readiness. Each isolated observation runs in its own process with
a 120-second watchdog. Keep its observation.log in private scratch.
Preserve the first failure, phase and participant diagnostics. Report
missing readiness separately from a failure after cancellation. Do not
reuse partial runs or increase limits in response to a failure.

## Failure handling

Keep the entire private directory. Inspect attempt files, plan.json,
worker output.log, events.jsonl, warnings.jsonl, exit.json and any
unfinished.json. Logs may include local paths and tracebacks. Record
digests externally and disclose only redacted summaries. Local hashes
detect changes against trusted evidence and do not authenticate a host.
Resolve warnings, timeouts and failed cases before another pair.
A later pass does not clear an unexplained failure. Stop only processes
owned by the run. Ordinary pytest is the fallback if the optimized
runner cannot establish equivalence.
