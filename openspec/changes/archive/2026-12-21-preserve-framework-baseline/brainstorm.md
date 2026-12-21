# Brainstorm

## Outcome and acceptance criteria

M01 first change under docs/implementation-roadmap.md. Make a recoverable, privately verified source inventory before considering any integration. Demonstrate ARC-003 and G1, G2 and G4. Hand off the source identity for G3 to verify-framework-compatibility. Preserve current decisions and every existing edit.

## Current evidence and constraints

At d7a76f5 all local branch tips are reachable. The committed src and tests trees match 3dc7c91. Eleven worktrees were visible. The recovery checkout had 24 unstaged tracked changes and two untracked compact-edit files. The original checkout had an unrelated untracked handoff. A branch merge or tracked diff alone cannot preserve these states. WorkspaceManager captures contract-owned work, a different scope from inventorying operator edits.

## Alternatives and trade-offs

A stash changes the original and can omit untracked files. Collecting branches alone loses working bytes. Choose a private snapshot with separate index and working layers, rehearsal in isolated copies and an explicit delta disposition report.

## Decisions and assumptions

The owner requires all uncommitted changes preserved. Counts are observations, never an allowlist. Assume the unchanged committed tree provides the pre-optimization reference. Keep uncertain policy changes and optimization candidates separately recoverable until measured and authorized.

## Open questions

No planning blocker. Ownership ambiguity or drift at Apply stops affected integration. Canonical promotion remains a separate decision.
