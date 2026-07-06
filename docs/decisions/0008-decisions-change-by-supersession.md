# ADR-0008: Decisions Change By Supersession

Status: accepted.

> "If you don't see the use of it, I certainly won't let you clear it
> away."
>
> - G. K. Chesterton, *The Thing* (1929), "The Drift from Domesticity."

## Context

Accepted decisions should remain inspectable after they change. Silent
rewrites make it hard to know what governed past work or why a rule was
changed.

## Decision

Accepted decisions change by supersession.

A later ADR may supersede, amend, refine, or retire an earlier ADR. The
new ADR must name the earlier decision and state what changed.

## Requirements

- Accepted ADR bodies are historical records.
- Status changes must be visible in the index or metadata.
- Reversal, refinement, or retirement needs a new accepted decision.
- Safeguards retire only by explicit review that names what they
  protected, whether the risk remains, what supersedes them, and what
  breaks if they are removed.

## Rejected

- Editing accepted decisions in place to make history cleaner.
- Letting old safeguards disappear by drift.
- Treating cleanup as outside governance.

## Consequences

Monad can reduce policy sediment while keeping decision history
auditable.
