# Distributions

Status: accepted current-state spec.

Monad core governs how work may become accepted.

A distribution governs what good evidence looks like for a domain.

## Distribution Contract

Each distribution states:

- domain;
- intended users;
- inherited Monad major line;
- core rules that remain unchanged;
- added registers, templates, gates, or review rules;
- domain evidence rules;
- domain review gates;
- explicit divergence from core, if any.

Distributions may add ceremony when the domain needs it. They must not
silently change the rule that humans accept work.

## Starter Distributions

- `monad-swe`: software engineering.
- `monad-research`: research and synthesis.
- `monad-writing`: drafting, editing, and publishing.
- `monad-game`: game design and production planning.

Agent-workspaces are a future candidate, not a starter distribution in
this draft.

## Promotion Rule

Keep a rule project-local unless reuse is clear.

Move a rule into a distribution when multiple projects in the same
domain need the same evidence, review, gate, or register shape.

Move a rule into core only when it is domain-independent and core would
be easier to bypass without it.
