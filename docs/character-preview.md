# Character preview study

Run from the isolated framework worktree with frozen dependencies. Set BLENDER_EXE to the reviewed Blender 5.3 executable and PREVIEW_PRIVATE to a fresh, short, private absolute directory outside source control. Unity CLI must resolve Editor 6000.7.0f1 with Windows standalone support. No downloads, hosted providers or game files are required. Only run reviewed scripts and authorized tools. Blender Python runs with the operator's privileges.

Run `uv run python scripts/verify_character_preview.py explore` for one original Pip study and two 960 × 600 reference renders. Run `uv run python scripts/verify_character_preview.py inspect` once to compare the import and freeze the review package. Review direction and placeholder separately. The exploration grants no production, replacement or delivery rights. Keep failed studies private. To roll back, stop only the study session, retain the failing evidence and return to the previous verified directory. Never retry over a frozen source.

The pip-1 path supports only triangle corners expanded from rigidly weighted parts, metres, X right, Y up and Z forward after exchanging Blender Y and Z and reversing winding. Rest positions are absolute. Per-corner UVs index an uncompressed point-sampled PNG palette with a single Standard material. The adapter records effective mesh, hierarchy and material values after prefab instantiation. This does not qualify general interchange formats, arbitrary shaders or blended weights. The source includes the editable armature, timeline and external palette. Reopening in a second folder must resolve that folder's palette and reproduce the export.

Production stages are source, motion, media and scene. Require explicit human direction for novel styles, a separate decision before swapping the placeholder in a successor, and human composition review of the resulting candidate. Keep the original scene and its references frozen.

## Production checks

Set PIP_APPROVED to the exact review.json SHA-256 only after the owner's decision. Select a new alphanumeric PIP_STAGE for each calibration. Run the same runner with source then motion then media. Keep the directory and approved revision consistent across these commands. The source probe uses a disposable copy, temporarily hiding the capsule without saving. All three motion defects are injected independently at one second. Sample from rest through greeting and back to rest every 250 ms over two seconds. Compare degrees, seconds and metres against the profile. Measure contact on baked vertices. Render these measured vertices for synchronous captures to avoid reading a stale renderer buffer.

The media probe uses the reviewed pip-1 and PNG inputs and a locally synthesized 48 kHz PCM16 mono cue. Use the Editor listener output to measure first and last samples above 0.001 and compare to the one-second event and 250 ms duration with 65 ms tolerance. This does not measure physical speaker latency. No network or alternative provider is authorized.

Replacing the capsule requires a separate owner decision. Keep the reviewed scene, Presenter object and capsule references intact. In a private successor only, deactivate the capsule and instantiate the verified prefab beneath Presenter. Repeat interaction and visual checks against that exact successor before composition approval.

## Isolated successor and replay

1. Run `uv run python scripts/verify_character_preview.py plan` after media verification. This validates the scene, prefab, retained assets, conversion, motion and cue, demonstrates denial and prints the replacement digest.
2. Only after a separate human decision, supply the approved digest in PIP_REPLACEMENT and a fresh alphanumeric PIP_RUN. These are trusted operator inputs. Keep the private directory and approval records under host control. Run the same script with `assemble`. The scene claim covers the published dependency closure, staging, save and reopen. Never reuse an occupied directory or release a failed writer's claim without matching its nonce, terminated process and private effects.
3. Run `scene` once with permission to open the isolated Editor and build a Windows x64 player. The interactive panel accepts pointer input. The automated exercise dispatches logical pointer coordinates through the same hit tests and handlers in both hosts. It checks English and German, wrong binding, long captions, face obstruction, greeting, loop and measured listener output. It does not certify physical mouse events, display scaling or speaker latency. Return to the built player after completion for manual interaction. The completion marker disables the automated exercise.
4. Keep the host-recorded SHA-256 of handoff.json separately. Supply it in PIP_HANDOFF and use `audit` to reopen the exact folder, check all hashes and re-evaluate both hosts without relaunching them. Capture files use live or player, followed by binding, overflow, occlusion or locale index (0 English, 1 German) and rest, greet or loop. Regions use top-left pixel coordinates in the 960 × 600 camera render. A negative capture documents an injected condition. It grants no acceptance. Human composition approval applies only to the reviewed candidate.

| Private record | Read and replay | Resume and migration |
| --- | --- | --- |
| Current profile and pinned pip-1 package | Read after checking the approved manifest and relocated export | Stage only into a new successor under current grants |
| Schema 1 handoff | Audit the original host directory and binaries against the external digest | Evidence only. No grant, automatic migration or dispatch |
| Unpinned, future, incomplete or corrupt evidence | Preserve separately for diagnosis | Unsupported |

The follow-up receives raw observations, source pins and expected faults. Independent measurements of visual differences, timing sensitivity, frame performance, review calibration and longer journeys remain separate.

Build identity includes all files in the Windows output directory, ordered by relative path. Some earlier sessions recorded only executable and global game manager identity in the launch field. Never treat that field alone as unique. Replay of those sessions requires an independently pinned handoff and an exact complete build tree.

## Calibration integrity during reuse

The approved replacement pins conversion.json inside the selected calibration stage. Its file names are relative to that stage. Candidate validation verifies the report digest and review identity, then checks the recorded measurements and frames individually. The runner repeats these checks under the scene claim, between the build and player launch and before accepting replay or publishing a handoff. These are blocking checks at operation boundaries. They do not provide an atomic snapshot of a concurrently changing directory.

A missing or changed calibration evidence diagnostic names the affected relative file. An invalid conversion.json diagnostic can also indicate a malformed digest, missing report pin, unsafe path, failed conversion or mismatched review. Keep the failed record and completed build private. Inspect the original pinned package read-only. Restore only an independently verified copy of the exact bytes in an authorized workspace before retrying audit. Never recompute expected hashes from damaged inputs or issue a new receipt to make a replay pass. Historical decisions remain available. A failed verification grants no launch or recovery authority.
