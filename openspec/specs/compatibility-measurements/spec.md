# compatibility-measurements Specification

## Purpose

Ensure simulated compatibility evidence satisfies the same pinned comparison when generated and when presented for a readiness decision.

## Requirements

### Requirement: Verify both sides of all simulated cases

The assessment SHALL require the complete pinned reference and candidate outcomes for clean, diagnostic repair, oversized component, interrupted request and visual revision cases. Each outcome, call count, repair count, confirmed amount and held amount MUST match in value and JSON representation, including integer versus floating-point counts. An invalid comparison MUST block a decision without disclosing payloads.

#### Scenario: Equivalent numbers with different types
- **WHEN** either side substitutes a boolean or a floating-point value for an integer in any case, even when both sides agree
- **THEN** the assessment rejects the comparison before requesting a vote

#### Scenario: Incorrect or incomplete case
- **WHEN** a case, side or field is missing, unexpected or altered, including a changed interrupted reservation
- **THEN** the assessment rejects the evidence without changing the underlying reservation or retrying the operation

### Requirement: Preserve the comparison summary

The assessment SHALL require the exact approved summary, including one integer sample per case, unavailable variation, simulated units and the limitations statement. It MUST keep simulated counts separate from lexical measurements and provider usage.

#### Scenario: Unsupported sampling claim
- **WHEN** the sample count is true, 1.0 or any value other than integer one, or variation is reported as zero
- **THEN** the assessment rejects the summary before a decision

#### Scenario: Misrepresented scope
- **WHEN** the comparison is missing or malformed, includes extra fields, omits limitations or claims provider units
- **THEN** no owner vote is requested and the assessment remains unapproved

### Requirement: Preserve valid decisions across equivalent representations

Single-run and successor assessments SHALL ignore JSON object key order, retain array order and bind the validated measurements to the existing decision. Changed measurements MUST invalidate a pending positive result without repeating the vote.

#### Scenario: Genuine reordered comparison
- **WHEN** the only difference from a genuine comparison is object key order and all independent gates pass
- **THEN** the assessment presents the same report digest once and respects the owner's decision

#### Scenario: Evidence changes during review
- **WHEN** the comparison changes during evidence resolution or a positive vote
- **THEN** the assessment withholds readiness at the next decision boundary with no repeat vote, dispatch or delivery
