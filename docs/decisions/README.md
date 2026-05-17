# Architecture Decision Records

> "A new person coming on to a project may be perplexed, baffled,
> delighted, or infuriated by some past decision. […] the development
> team becomes afraid to change anything and the project collapses
> under its own weight."
> — Michael Nygard, "Documenting Architecture Decisions" (2011)

Structure decisions and *why* — the rationale and the rejected
alternatives — for choices a future contributor (human or model
reading cold) would otherwise be tempted to "fix" without knowing
why. The Chesterton's-fence sign.

This directory is the operational *practice doc*. The **decision** to
govern this way — with its rejected alternatives — is frozen in
[0001](0001-layered-doc-and-decision-model.md); this README is the
how, that ADR is the why. (That split is itself the model: see 0001.)

**The practice:**

- One numbered file per load-bearing structure decision. Never bundle
  several decisions into one file — you could not then supersede one
  clause without rewriting the rest, and append-only granularity
  breaks.
- **Append-only.** A reversed decision gets a *new* ADR that says
  "Supersedes NNNN"; the old one is never edited, only marked
  `Superseded by`.
- The affected artifact carries a one-line **fence-sign pointer** to
  its ADR (a reference, not the rationale inline — rationale in the
  artifact body would be context-contamination).
- ADRs are the *designated* home for decision-archaeology. The
  reasoning, the rejected path, "this was a false binary we
  collapsed" — correct here; the same sentence in a spec or a
  source file is contamination.
- An ADR records the *decision and the why*, not the running
  procedure. The procedure (how to do it this week) is Memory. A
  practice that lives **only** in Memory has no Chesterton's fence
  and will be tidied away by someone who does not know why it exists.

**The layer model (no overlap):**

| Layer | Records |
|---|---|
| Spec | what the design **is** now |
| ADR | **structure** decisions — why, what was rejected, supersession |
| Memory | **practice** — how we work, cross-session continuity |
| Commit message | what changed in this one diff |

The boot-loader (e.g. `CLAUDE.md`) *points at* these layers so a cold
session loads the model without reading every ADR. It is a pointer,
never a home for rationale.

**ADR-worthy test:** load-bearing **and** a cold contributor would
plausibly undo it without the recorded why. Operational tuning fails
this test (Memory-only is correct). A rule whose natural default is to
violate it passes hard.

## Index

- [0001](0001-layered-doc-and-decision-model.md) — Adopt the layered documentation & decision model (constitutional; the meta-decision every other ADR presupposes) — *Accepted*
- [0002](0002-delegated-framing-is-drafter-contribution.md) — Delegated/relayed framing is the drafter's contribution; joint review before acceptance ("bridging-ghost-writing") — *Accepted*
- [0003](0003-verified-work-discipline.md) — Verified-work discipline: gate on machine-checkable outcomes; never assert unverified work — *Accepted*
- [0004](0004-fan-out-quarantine-review.md) — Independent work fans out to parallel drafts in quarantine; nothing graduates without a consolidated review — *Accepted*
- [0005](0005-spec-layer-instantiated.md) — The Spec layer is instantiated: current-state docs in `docs/spec/`, rationale by fence-sign pointer (instance of 0001) — *Accepted*
- [0006](0006-verified-human-quote-epigraph.md) — Every README, CLAUDE.md, and ADR carries one verified human-quote epigraph (instance of 0001; rests on 0003) — *Accepted; count amended for the root README by ADR-0012 (a second "why" epigraph)*
- [0007](0007-epigraph-provenance-in-spec-layer.md) — Epigraph provenance is recorded as Spec-layer current-state (`docs/spec/epigraphs.md`), not left in quarantine (extends 0006; instance of 0005) — *Accepted*
- [0008](0008-start-by-template-inheritance-by-decision.md) — Start from monad by template/copy, never fork; governance inherited by deliberate ADR, never by merge (instance of 0001; rests on 0004; pairs with 0007) — *Accepted*
- [0009](0009-generalisation-subset-recorded-residual.md) — monad is a deliberate generalisation of a subset; the un-generalised disciplines (principal-review register, joint-review bar, standalone human-intuition principle) are a recorded residual, not a silent omission (instance of 0001; rests on 0007/0008) — *Accepted; residual discharged — items 1–2 as inherited teaching (ADR-0010), item 3 as Memory stance (ADR-0011)*
- [0010](0010-for-the-human-register.md) — A fenced human-addressed register (`docs/for-the-human/`): inherited teaching, byte-verbatim, framed not mutated, never citable as ground (instance of 0001; ADR-0006 universal; begins discharging the 0009 residual) — *Accepted*
- [0011](0011-uncaptured-human-as-practice.md) — The uncaptured-human stance is Memory practice, not criteria; the incident stays in the parent (instance of 0001; completes the 0009 residual; sibling to 0010) — *Accepted*
- [0012](0012-readme-second-why-epigraph.md) — The README carries a second, "why", epigraph; ADR-0006's "exactly one" is amended for the README only (instance of 0001; amends 0006) — *Accepted*
- [0013](0013-adopt-mit-license.md) — Adopt the MIT License for the repository; the `LICENSE` file is the governed artifact kept byte-exact, its fence-sign pointer carried in the README, not inline (instance of 0001; interacts with 0008) — *Accepted*
