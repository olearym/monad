# ADR-0006: Drafts, Review, And Acceptance

Status: accepted.

> "Looked at from one side, the wall enclosed a barren sixty-acre
> field... in quarantine."
>
> - Ursula K. Le Guin, *The Dispossessed* (1974), ch. 1.

## Context

Agent-assisted work needs parallelism, but delegated output must not
enter accepted state merely because it exists or because it is useful.

Earlier Monad practice used a review-pending directory as the quarantine
fence because parallel agents could write into one shared checkout. In
v2, agents can work in isolated worktrees and branches. The constraint
changed, so the mechanism changes.

The rule does not change: acceptance is an action by the principal, not
a state a draft drifts into.

## Decision

Fan-out happens in isolated branches or equivalent isolated review
containers. The pull request is the quarantine. The principal's merge is
the acceptance act.

Delegated, relayed, generated, or parallel work is draft material until
the principal reviews and accepts it. In branch-based work, acceptance
is the principal's merge or another explicit principal action recorded
with the review.

## Requirements

- Parallel agents use separate branches, worktrees, or equivalent
  isolated review containers.
- Branches may overlap in files or ideas. They do not collide in the
  active tree until integration.
- The pull request diff is the quarantine fence. A branch that has not
  been merged is draft material.
- Only the principal merges or otherwise records acceptance.
- CI, checks, and branch gates may supply required evidence, but they do
  not accept the work.
- Draft status must be visible inside artifacts when the artifact may be
  read outside the pull request context.
- Draft material must identify its source when source matters to review.
- Pull request review must preserve caveats, unknowns, known-open items,
  and human judgement items.
- When several accepted or pending branches interact, consistency work
  happens at integration time: rebase, renumber, resolve conflicts, fix
  cross-references, and state what changed.
- Companion artifacts, such as rendered HTML previews, may travel in the
  same pull request as the document or ADR they support. They are the
  drafter's contribution, not the decision itself, and inherit the same
  draft status and quarantine.

## Rejected

- Letting parallel drafts write directly into main without review.
- Treating merge as acceptance when the merge is performed by a
  mechanism rather than the principal.
- Auto-merging agent output because checks passed.
- Requiring up-front non-overlapping file ownership as the only way to
  avoid collision when branch isolation is available.
- Treating a summary of draft material as accepted synthesis.
- Treating a companion artifact as the accepted decision.

## Consequences

Monad can fan out work without losing the acceptance boundary. Isolation
moves from convention to git or equivalent review infrastructure.

This is not a reversal of the rule against acceptance-by-mechanism. The
merge counts as acceptance only because it is the principal's own
reviewable action. A bot, check, or unattended automation merging work
would still violate the rule.

The cost changes shape. v1-style batch review reduced conflicts up
front through pre-assigned ownership and one consolidated review. v2
allows more overlap, but pushes consistency work to integration time.
The later branch adapts: rebase, renumber, resolve cross-reference
drift, and make the final accepted record coherent.

Practice guidance lives in `docs/practice/agent-work.md` and
`docs/practice/review.md`.
