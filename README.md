# Monad

> Autonomy may scale only when auditability scales with it.

Monad is a governance model for human-led, agent-assisted work.

It gives teams a small set of operating rules for delegating work to
agents without losing decisions, evidence, provenance, or accountability.
Agents may draft, research, implement, summarize, test, and review.
Humans accept the work.

The core value above means agents can be given more room to act only
when the record of their work is strong enough for a human to review.
More autonomy needs better evidence, clearer ownership, and a visible
path from request to result.

Monad is not a project-management system and it is not a replacement for
judgement. It says what is draft, what is accepted, what evidence
supports a claim, and who is responsible for the final call.

## Core Loop

1. Delegate work with enough context to make the result reviewable.
2. Keep agent output draft until it is reviewed.
3. Attach evidence for claims, checks, and changes.
4. Surface uncertainty, known-open work, and human judgement items.
5. Have a human accept, reject, or redirect the work.
6. Preserve accepted decisions and supersede them explicitly when they
   change.

## Acceptance

Agent output is not accepted because it exists. A passing check is not
acceptance. A confident summary is not acceptance.

Work becomes accepted only when the responsible human accepts it under
the project's rules.

A check can show that a defined condition passed. It can make review
easier. It cannot decide that the work is correct, complete, or worth
accepting unless the human has delegated that exact decision under an
auditable rule.

## What This Tree Contains

- `AGENTS.md`: the agent boot-loader.
- `CLAUDE.md`: a compatibility pointer to `AGENTS.md`.
- `docs/decisions/`: accepted ADRs for the v2 governance rules.
- `docs/spec/`: accepted current-state specs.
- `docs/practice/`: accepted reusable working practice.
- `docs/lineage/`: accepted major-line lineage records.
- `distributions/`: accepted starter domain distributions.

## Distributions

Monad core governs how work may become accepted.

A distribution governs what good evidence looks like in a domain.

Starter distributions:

- `monad-swe` for software engineering.
- `monad-research` for research and synthesis.
- `monad-writing` for drafting, editing, and publishing.
- `monad-game` for game design and production planning.

Agent-workspaces may become a future distribution, but they are not a
starter distribution in v2.

## Major-Line Status

Monad v2 is the current major line. New adopters inherit active v2 only.
Release fields and descent records live in `docs/spec/lineage.md` and
`docs/lineage/`.

Monad v1 is retired and preserved for existing pinned adopters. v1 is
not part of the active v2 inheritance tree.

## Public Boundary

Public Monad material must be self-contained. It may learn from private
project experience, but public rules cannot rely on private Legacy,
Zohar, Metis, or other inaccessible evidence.

If private material informs public Monad, the public artifact must state
the rule in public-safe terms and supply enough context for a new
maintainer to review it without private access.

## License

Monad v2 remains MIT-licensed. See `LICENSE`.
