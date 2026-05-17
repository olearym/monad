# CLAUDE.md — boot-loader

> "A map is not the territory it represents, but, if correct, it has
> a similar structure to the territory, which accounts for its
> usefulness."
> — Alfred Korzybski, *Science and Sanity* (1933), p. 58

This project is governed by a layered documentation & decision model. A
cold session loads that model **by reference** from the pointers below
and does not restate any rationale. This file is a map, not a manual:
pointers and the operational loop only. The "why" lives in the ADRs; do
not copy it here.

## Layers (one home per fact, no overlap)

- **Spec** — what the design *is* now (current state only).
- **ADR** — structure decisions: choice, why, rejected, supersession → `docs/decisions/`.
- **Memory** — operational practice; cross-session continuity → `memory/` (index: `memory/MEMORY.md`).
- **Commit message** — what changed in one diff.

## Decisions (by number and path)

- **ADR-0001** (constitutional) — the layered doc/decision model every other ADR presupposes → `docs/decisions/0001-layered-doc-and-decision-model.md`
- **ADR-0002** — delegated/relayed framing is the drafter's contribution; joint review before acceptance → `docs/decisions/0002-delegated-framing-is-drafter-contribution.md`
- **ADR-0003** — verified-work discipline: gate on machine-checkable outcomes → `docs/decisions/0003-verified-work-discipline.md`
- **ADR-0004** — independent work fans out to quarantined parallel drafts; nothing graduates without consolidated review → `docs/decisions/0004-fan-out-quarantine-review.md`
- **Practice / how** — writing and superseding ADRs → `docs/decisions/README.md`

## Beyond the four layers

- `docs/for-the-human/` — inherited teaching, addressed to your human
  collaborators, not the apparatus. Read for formation; **never cite
  it as ground** for a decision (→ ADR-0010).
- The uncaptured-human stance — when sound apparatus is closing over a
  human's unstateable wrongness-signal, stop and surface; only the
  principal closes it. Memory practice, not criteria
  (→ `memory/practice_uncaptured_human.md`, ADR-0011).
- Full ADR index (0001–0013) and the layer table:
  `docs/decisions/README.md`.

## Tooling

- `tools/rot_check.py` — doc/data consistency check (part of the change gate).

## Change loop

1. Read fresh — load the relevant layer/ADR before acting.
2. Present the change against the relevant ADR / acceptance bar.
3. Principal directs.
4. Edit.
5. Gate: process exit code **and** `tools/rot_check.py`; never grep or eyeball (→ ADR-0003).
6. Scoped commit; tests/checks ship **with** the change, not after.
7. Parallel/delegated work goes to `docs/review-pending/`; it graduates only via the ADR-0004 consolidated review.

Acceptance is the principal's explicit act (→ ADR-0002, ADR-0004), never drift.
