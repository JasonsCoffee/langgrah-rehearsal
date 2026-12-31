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
