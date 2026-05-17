# Practice — fan-out, quarantine, consolidated review

Fence-sign: docs/decisions/0004-fan-out-quarantine-review.md — that ADR holds the why; this file is the how.

## Before dispatching any parallel/delegated work (coordinator, once)

Pay coordination up front:

1. Pre-assign file ownership: each agent owns **exactly one**
   non-overlapping file. No two agents touch the same file.
2. Pre-assign numbering and cross-references so returned drafts are
   internally consistent without later reconciliation.
3. Hand each agent its single file + its numbers/cross-refs in the
   dispatch.

## Where drafts land

- Every parallel/delegated draft is written to `docs/review-pending/`.
- Each draft is headed exactly: `DRAFT — NOT ACCEPTED —
  review-pending`.
- Never write parallel/delegated output directly into the canonical
  tree (ADRs, spec, code). Outside quarantine there is no fence.

## Graduation — the consolidated review (non-skippable)

- Nothing moves to an ADR, spec, code, or a commit without an explicit
  consolidated review where the principal directs, item by item, what
  is accepted.
- Acceptance is an action the principal takes — never a state a draft
  drifts into. No auto-merge. No implicit "looks fine, ship it."
- This review is where practice_delegated_framing.md (draft framing is
  drafter contribution) and practice_verified_work.md (claims gate on
  real signals) are actually enforced. Hold the review even when
  fan-out produced clean-looking output — that is exactly when it is
  most load-bearing.
