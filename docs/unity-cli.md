# Unity CLI verification host

Use the official Unity CLI with the Unity Pipeline package for new dedicated
Unity 6 hosts. The legacy BridgeTransport remains an explicit choice for
older targets. No CLI failure triggers HTTP fallback or editor startup.

## Prepare a separate host

1. Create a dedicated game worktree with its own Library. Keep the interactive
   checkout and all coding worktrees separate. Match ProjectVersion.txt.
2. Install the Unity CLI and confirm `unity --version`. The adapter was
   developed against CLI 1.0.1 and Pipeline 1.1.0. Set `UNITY_CLI` only to
   select a trusted executable outside PATH.
3. Copy the contents of the framework's `unity/` package into the dedicated
   host's `Packages/com.unitycoder.verification/` including all metadata.
   Keep the host overlay separate from candidate delivery. Do not install
   a second copy of the verifier under Assets. Check the lockfile after import.
4. With permission, open only the dedicated host at the pinned editor version.
   Let import and compilation finish. The editor needs Pipeline 1.1.0 or later,
   Newtonsoft.Json and the Unity Test Framework. The package has no player
   assembly. Use the commands below from the framework root.

```powershell
$env:UNITY_HOST = '<dedicated-host>'
unity status --json
unity command --project-path $env:UNITY_HOST --result-only framework capabilities
uv run --frozen python -m unity_coder.adapters.unity.cli $env:UNITY_HOST
```

Preflight checks the exact project path, pinned editor version, protocol,
compile and tests modes, idle state and active ticket. A closed editor returns
`EDITOR_NOT_RUNNING`. If Pipeline discovery cannot reach the editor, the
adapter also consults `unity status --json` for a blocking dialog on the same
project. Resolve the dialog before retrying. For an administrator warning,
use a non-elevated desktop session. Never loop on open or auto-dismiss the
dialog. An unavailable verifier can indicate a missing package,
failed imports or an editor still reloading. Resolve host errors before dispatch.

## Trusted worker

Construct `CLITransport(host)` from `unity_coder.adapters.unity.cli` and pass it
to `VerificationLadder`. Call `preflight()` before changing the host overlay
and `refresh()` after materializing it. Recheck the candidate hash before and
after verification. The active isolated demos use this path. No port discovery,
shell command interpolation or project selection by display name is required.

Asset import uses `unity command asset refresh` targeted with `--project-path`.
The host must settle after refresh. For compile and EditMode tests the adapter
writes the canonical request and mode to `.agent/verification/<ticket>/request.json`
under the host. The ticket is the SHA-256 of that envelope. The only argument
to the custom `framework verify` command is this ticket. Pipeline invokes
the existing TestRunnerApi helper on the editor thread. The CLI acknowledgement
alone cannot complete either gate. The worker waits for the matching immutable
result.json and uses the same evidence checks as the legacy transport.

The generic CLI test summary alone does not establish the required candidate,
test discovery and setup-failure evidence. Preserving the callbacks also keeps
the compile gate separate from behavior testing. If the command times out,
keep its intent and inspect the result before any recovery. An identical
request can read its existing callback and cannot resubmit the operation.
Never remove pending evidence to force another attempt.

Verify a live host with the isolated demo's compile-inclusion probe and
EditMode fixture before relying on it for feature delivery. Offline tests
and external C# compilation cannot establish live Editor behavior.

See [Unity Pipeline](https://docs.unity.com/en-us/unity-cli/unity-pipeline/unity-pipeline-package)
and the [CLI command declaration guide](https://docs.unity3d.com/Packages/com.unity.pipeline@1.1/manual/declare-a-command.html).
