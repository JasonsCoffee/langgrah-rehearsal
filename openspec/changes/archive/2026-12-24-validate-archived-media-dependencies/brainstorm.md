# Brainstorm

## Outcome and acceptance criteria

Close the W1 finding from the archived revalidate-playable-reviews report for M09. A reviewer must receive an original only while the evidence supporting that capture remains intact. Verify consistent decisions on inspection, first read and repeated reads under DEV-004 and the linked E5 evidence checks in docs/framework-capabilities.md and docs/engineering-requirements.md.

## Current evidence and constraints

Reproduced in the disposable study fixture from tests/test_playable_archive.py. Added an RGB companion to the pinned capture manifest before opening. After successful inspection and image retrieval, replaced only the RGB bytes. Inspection reported “Original evidence changed” while the media reader returned five synthetic PNG bytes. No retained evidence was edited.

In scripts/verify_playable_review.py, observe compares session contents against the manifest for ready reviews. The media grant checks the receipt digest but misses changes beneath that receipt. Media.read in src/unity_coder/playable_review.py checks the image bytes and calls the grant twice. The unchanged image passes both times. The current regression cases cover changed receipts, permissions and archive inputs.

## Alternatives and trade-offs

Refreshing the browser more often leaves direct and repeated requests exposed. Replaying the whole study per frame adds unrelated work. Share the capture validation rule between inspection and media and check the complete owning session at disclosure. Keep broader inspection checks intact.

## Decisions and assumptions

The owner requested a corrective proposal and preservation of all pending work. Treat the pinned session inventory as the existing dependency boundary. Use synthetic evidence for failure injection and authorized originals for read-only replay. No new vote or delivery authority.

## Open questions

None blocking this proposal. Measure playback during Apply before considering further optimization.
