# Distribution Practice

Status: accepted practice.

## Authoring Rule

Keep a distribution short enough to use.

Its job is to say what the distribution adds to Monad core, what it does
not change, and what evidence counts in its domain.

## Boundary Test

Put a rule in core only when every Monad project needs it to keep
delegated work auditable and accepted by humans.

Put a rule in a distribution when a domain needs reusable evidence,
review, gate, or register rules.

Keep a rule project-local when it names one project's people, product,
repository, commands, risks, tools, taste, or history.

## Distribution Review

Before accepting a distribution, check:

- Does it name the inherited Monad line?
- Does it preserve core acceptance semantics?
- Does it define domain evidence instead of repeating core?
- Does it avoid private or project-local material?
- Does it name explicit divergence from core, if any?
- Is the manifest plain enough for a new adopter to use?

## Future Candidate

Agent-workspaces may become a distribution later if the reusable shape
is clear: per-turn receipts, replayable handoffs, divergence logs,
continuity records, and authority maturity records.
