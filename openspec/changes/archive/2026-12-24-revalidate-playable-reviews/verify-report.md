# OpenSpec Verify — revalidate-playable-reviews

| Dimension | Result |
| --- | --- |
| Completeness | Superpowers, five artifacts, 15/15 tracked tasks, two modified requirements |
| Correctness | Both requirements implemented, all 13 scenarios examined, one partial scenario |
| Coherence | Guarded decision boundary and separate archive session follow the design. Dependency checks differ between inspection and media. |

No critical issues. One warning to address. Ready for archive with the limitation below.

## Correctness and scenario coverage

- Decide separately on the current revision. src/unity_coder/core/playable_review.py:103–168 and src/unity_coder/playable_review.py:142–224 bind guarded observations, history and owner actions. tests/test_playable_decisions.py and tests/test_playable_readiness.py:43–98 cover owner choices, premature acceptance, material change, withdrawal during submission, reopening unready and stable eligibility. The original W1 probe is covered. Operational hosts must serialize eligibility publishers with the decision guard.
- Inspect original evidence in context. scripts/verify_playable_review.py:220–353, src/unity_coder/playable_review.py:17–45 and 176–211, and src/unity_coder/review_workspace/review.js:39–108 implement paired selection, unavailable samples, revocation and historical display. tests/test_playable_workspace.py:55–104 and tests/test_playable_archive.py:80–141 cover comparison, mismatches, revocation, restart, refused effects, archive substitution and active route loss. The original W2 path failure is resolved. Substitution coverage is partial for a changed companion file.

## Warning W1 — Recheck capture dependencies on media reads

In a disposable archive fixture, added an original RGB companion to the image session and pinned the updated file manifest before opening. Both inspection and the selected image succeeded. Changed only the RGB bytes after opening, leaving the receipt and PNG unchanged. Inspection denied the observation with “Original evidence changed” but the same media read still returned the five synthetic image bytes. No retained study files changed.

scripts/verify_playable_review.py:301–313 checks files against the session manifest. The media authorization at lines 327–335 verifies the receipt digest and the media reader verifies the PNG itself. Neither repeats the companion check. For the “Lose or substitute the archive” scenario, make both reads enforce current capture dependencies before disclosure. Add a regression changing a sibling raw frame or measurement without changing the manifest or selected PNG. Require both inspection and media to refuse it, including on repeat access, and verify unchanged captures still work.

## Verification evidence and limits

Fresh focused pytest run passed 139 tests including playable reviews, controls, integrated media, presentation, creative baselines and parallel direct receipts. All 206 frozen files matched. JavaScript syntax and strict change validation passed. Replayed 144 originals and verified the archived delta, assessment input, Judge and owner records against their pins. Evidence 1075bac0 retained one revision request and separate behavior and visual votes. Delivery remained false.

Used Apply evidence for Edge restart, 1417 offline passes and graph discovery. No fresh Unity build, model request or owner decision. DEV-005 readiness and E5 historical decisions verified. DEV-004 archive reopening works with the disclosure limitation above. M09 remains open for corrective work and controlled delivery.
