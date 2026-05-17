# monad

> "Every piece of knowledge must have a single, unambiguous,
> authoritative representation within a system."
> — Andrew Hunt & David Thomas, *The Pragmatic Programmer* (1999),
> p. 328

> "Instead of imagining that our main task is to instruct a
> *computer* what to do, let us concentrate rather on explaining to
> *human beings* what we want a computer to do."
> — Donald E. Knuth, "Literate Programming," *The Computer Journal*
> 27(2):97 (1984)

monad is a small template you copy to start a new project — any kind
of project, not just software. It is not a tool you run or a library
you install; it is a set of decisions, already made and frozen, about
where a project keeps what it knows, plus just enough scaffolding to
keep those decisions honest as it grows.

One thing to know up front: this README only points. It names each
rule and sends you to where that rule is explained; it does not argue
the reasons here. The reasoning lives in the ADRs so the two cannot
drift apart — and keeping it there is itself decision 0001. When you
want the *why*, open the ADR.

Most of monad is that core: it keeps what a project knows in four
separate places, with habits that keep each honest. Two things sit
*outside* that core, on purpose. `docs/for-the-human/` holds writing
meant for people to learn from — kept word-for-word, and never quoted
as proof a decision is right (ADR-0010). And a few things aren't rules
at all but a way of working, kept in `memory/` (ADR-0011). Like the
rest of this file, that only points; the reasons are in those ADRs.

## Start here

1. Use this template or copy the tree + `git init` — never fork
   (ADR-0008).
2. Write a first ADR recording descent from `monad@<commit>`
   (ADR-0007).
3. Keep ADRs 0001–0013 (all of monad's current ADRs) as your
   inherited constitution; outgrow one only by a superseding ADR.
4. Read `memory/practice_*.md` first — they run the loop and are not
   optional.
5. Write your first ADR at the next free number (what you build and
   why) + its spec `docs/spec/<concern>.md`; add it to
   `docs/decisions/README.md`.
6. Run the gate before every commit.

## The decisions

Plain language only; the *why* and the rejected alternatives are
frozen in each ADR — this README points, never argues (that pointer
move is ADR-0001 itself).

- **0001** — Facts live in four non-overlapping homes; rationale only
  in ADRs; append-only; index carries status, bodies stay frozen. →
  `docs/decisions/0001-layered-doc-and-decision-model.md`
- **0002** — Anything a sub-agent, tool, or relay frames is a draft
  until you review it. →
  `docs/decisions/0002-delegated-framing-is-drafter-contribution.md`
- **0003** — "Done/verified/passing" is written only when a
  machine-checkable check produced it. →
  `docs/decisions/0003-verified-work-discipline.md`
- **0004** — Parallel work lands in quarantine and graduates only by
  your item-by-item review. →
  `docs/decisions/0004-fan-out-quarantine-review.md`
- **0005** — Current state lives in `docs/spec/`; rationale stays in
  ADRs via a fence-sign pointer. →
  `docs/decisions/0005-spec-layer-instantiated.md`
- **0006** — Every README, CLAUDE.md, and ADR carries one verified
  human-quote epigraph. →
  `docs/decisions/0006-verified-human-quote-epigraph.md`
- **0007** — Each epigraph's source and verification is recorded in
  `docs/spec/epigraphs.md`. →
  `docs/decisions/0007-epigraph-provenance-in-spec-layer.md`
- **0008** — Adopt by template/copy, never fork; later changes adopted
  by a deliberate ADR, never a merge. →
  `docs/decisions/0008-start-by-template-inheritance-by-decision.md`
- **0009** — monad is a deliberate generalisation of a subset; the
  un-generalised disciplines are a recorded residual, not a silent
  omission. →
  `docs/decisions/0009-generalisation-subset-recorded-residual.md`
- **0010** — A human-addressed register, `docs/for-the-human/`:
  inherited teaching, byte-verbatim, framed not mutated, never cited
  as ground. →
  `docs/decisions/0010-for-the-human-register.md`
- **0011** — The uncaptured-human stance is Memory practice, not
  criteria; the originating incident stays in the parent. →
  `docs/decisions/0011-uncaptured-human-as-practice.md`
- **0012** — The README carries a second, "why", epigraph; ADR-0006's
  "exactly one" is amended for the README only. →
  `docs/decisions/0012-readme-second-why-epigraph.md`
- **0013** — The repository is MIT-licensed; the `LICENSE` file stays
  byte-exact, its fence-sign pointer in this README, not inline. →
  `docs/decisions/0013-adopt-mit-license.md`

Full index and layer table: `docs/decisions/README.md`. The terse map
an agent loads: `CLAUDE.md`.

## The loop

Read fresh → propose against the relevant ADR → you direct → edit →
update the spec to the new is-now → gate → scoped commit. Checks ship
with the change. Parallel work fans out to `docs/review-pending/` and
graduates only at your review (ADR-0004).

## The gate

`python3 tools/rot_check.py`, stdlib only, from the repo root, before
every commit. Three buckets, never a bare "clean":

- **DETERMINISTIC** — a finding fails the gate (non-zero exit).
- **KNOWN-OPEN** — parked/acknowledged; listed, never an error.
- **HUMAN-JUDGEMENT** — surfaced for a person; never auto-passed,
  never fails the gate.

## Changing the rules

This README owns no decision. To change how the project is governed
you write or supersede an ADR — you do not edit this file. That is
ADR-0001 working as intended.

## License

MIT — see [`LICENSE`](LICENSE). Why MIT, what it does and does not
cover (the quoted epigraphs and the byte-verbatim inherited
`docs/for-the-human/` bodies are not relicensed), and why the
`LICENSE` file carries no inline pointer: `docs/decisions/0013-adopt-mit-license.md`.
