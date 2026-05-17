# monad

> "Every piece of knowledge must have a single, unambiguous,
> authoritative representation within a system."
> — Andrew Hunt & David Thomas, *The Pragmatic Programmer* (1999),
> p. 328

A small, domain-agnostic **project-governance template**. Copy it to
start a project that keeps its decisions, docs, and delegated work
honest as it grows.

monad is not a framework or a library. It is a set of frozen decisions
about *how a project records what it knows* — plus the minimal
scaffold that enforces them.

## Who reads what (three docs, no overlap — itself the model)

- **You, a human, deciding how to work** → this README: orientation
  and how to adopt.
- **A model/agent starting cold** → `CLAUDE.md`: a pointer map and the
  operational loop.
- **Anyone changing the rules** → `docs/decisions/` (the ADRs) and its
  `README.md` (the practice).

## The idea in one paragraph

Every fact a project accumulates has exactly one correct home, and the
homes do not compete: what the design *is* now, *why* it is that way,
*how* you work week to week, and *what* changed in one diff. Letting
them mix is what makes long-lived projects rot into changelogs no one
can read. monad freezes that separation, and three practices that
protect it.

## The decisions (plain language; the *why* is frozen in the ADRs)

By design this README does **not** argue these — it points. The
reasoning, and what was rejected, lives in the ADR so it cannot drift
out of sync. That pointer-not-rationale move *is* decision 0001.

- **0001 — Layered docs (constitutional).** Four non-overlapping homes
  for facts; rationale only in ADRs; append-only; an index carries
  live status while bodies stay frozen. →
  `docs/decisions/0001-layered-doc-and-decision-model.md`
- **0002 — Delegated framing is a draft.** Anything a sub-agent, tool,
  or relay frames is the drafter's contribution — reviewed before it
  is accepted or spoken in your voice. →
  `docs/decisions/0002-delegated-framing-is-drafter-contribution.md`
- **0003 — Verified work.** "Done" / "verified" / "passing" is written
  only when a real, machine-checkable check produced it. →
  `docs/decisions/0003-verified-work-discipline.md`
- **0004 — Fan out, quarantine, review.** Parallel work lands in
  quarantine; nothing graduates without your explicit, item-by-item
  review. → `docs/decisions/0004-fan-out-quarantine-review.md`
- **0005 — Spec layer instantiated.** Current-state lives in
  `docs/spec/` as living is-now docs; rationale stays in ADRs via a
  fence-sign pointer (an instance of 0001). →
  `docs/decisions/0005-spec-layer-instantiated.md`
- **0006 — Verified human-quote epigraph.** Every README, CLAUDE.md,
  and ADR carries one verified human quote; same no-fabrication bar
  as any claim. →
  `docs/decisions/0006-verified-human-quote-epigraph.md`
- **0007 — Epigraph provenance is Spec-layer.** Each epigraph's
  source and verification is recorded in `docs/spec/epigraphs.md`,
  never left in quarantine. →
  `docs/decisions/0007-epigraph-provenance-in-spec-layer.md`
- **0008 — Start by template, inherit by decision.** Adopt monad by
  template/copy, never fork; later changes are adopted by a
  deliberate ADR, never a merge. →
  `docs/decisions/0008-start-by-template-inheritance-by-decision.md`

Full plain index and the layer table: **`docs/decisions/README.md`**.

## Start a new project from monad

1. **Use this template** (GitHub → "Use this template") or copy the
   tree + `git init` — **never fork**. A fork keeps a live upstream
   that invites governance-by-merge; re-init gives a clean history.
   (Why: ADR-0008.)
2. **Record descent.** Your first ADR is an upstream-lineage record
   citing `monad@<commit>` — ADR-0007 applied to your own project.
3. Keep `docs/decisions/0001–0008` as your **inherited
   constitution** — append-only; outgrow one only by a superseding
   ADR.
4. **`memory/` is the *how* that runs the loop.** The `practice_*.md`
   are the operating instructions you follow each session, each
   fence-signed to its ADR. Read them first — they are not optional
   notes; without them the ADRs are inert.
5. **`tools/rot_check.py` is the gate.** It makes the invariants true
   instead of hoped. Run it before every commit; a deterministic
   finding *fails* the commit.
6. Write your first project decision at the next free number
   (`docs/decisions/0009-...md`) — *what you are building and why*;
   add it to the index, record its epigraph + provenance
   (ADR-0006/0007). Write your first spec, `docs/spec/<concern>.md`,
   as the **target is-now**, fence-signed to that ADR — no rationale,
   no history (`docs/spec/README.md`).
7. **The loop, per chunk:** read fresh → propose against the relevant
   ADR → decide → edit → update the spec to the new is-now (same
   change) → **gate (tests *and* `python3 tools/rot_check.py`)** →
   scoped commit. Checks ship *with* the chunk. Independent work fans
   out to `docs/review-pending/`, graduates only at consolidated
   review (ADR-0004).
8. **Adopting a later monad improvement is deliberate:** read its
   changed ADR, decide, write your own adopting or superseding ADR.
   Never `git merge` from upstream (ADR-0008).

## The daily loop

Read fresh → propose the change against the relevant ADR/bar → you
direct → edit → gate (test exit code **and** `tools/rot_check.py`;
never grep or eyeball) → scoped commit. Checks ship *with* the change,
not after. Parallel or delegated work goes to `docs/review-pending/`
and graduates only at your review. The terse version an agent loads:
`CLAUDE.md`.

## The gate

`python3 tools/rot_check.py` is the enforcement, not a nicety: it is
what makes the invariants true instead of hoped, and it runs before
every commit. Stdlib only, from the repo root. It reports in three
buckets and never prints a bare "clean" (success reads
`deterministic=OK`):

- **DETERMINISTIC** — machine-decidable; a finding here fails the gate
  (non-zero exit).
- **KNOWN-OPEN** — explicitly parked/acknowledged; listed, never an
  error.
- **HUMAN-JUDGEMENT** — surfaced for a person to reconcile; never
  auto-passed, never fails the gate.

## Changing the rules

This README orients; it owns no decision. To change how the project is
governed you write or supersede an ADR — you do not edit this file to
win an argument. That is decision 0001 working as intended, and the
first thing monad asks you to internalize.
