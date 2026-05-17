# 0009 — monad is a deliberate generalisation of a subset; the un-generalised disciplines are a recorded residual, not a silent omission

> "The limits of my language mean the limits of my world."
> — Ludwig Wittgenstein, *Tractatus Logico-Philosophicus* 5.6
> (1922), trans. C. K. Ogden

Status: **Accepted** — instance of ADR-0001; rests on ADR-0007
(recorded or dismissible) and ADR-0008 (inherited by decision, never
by drift).

monad did not spring from nothing. It is a domain-stripped
generalisation of an existing, larger body of working discipline.
Generalisation is selective by nature: some practices were lifted and
made domain-agnostic ADRs here; others were left in the originating
corpus and not carried up. That selection is a decision, and like
every decision in this model it is recorded, not left to be
discovered.

What was generalised is what these ADRs already are. What was **not**,
named here as an open residual:

- a **principal-review register** — a plain, full-specificity review
  channel in which the agent bears the decode cost, not the principal;
- a **calibrated joint-review acceptance bar** — explicit, reused
  drafted→ready criteria;
- the **human-intuition-is-first-class principle as a standalone** —
  that a person's felt judgement is load-bearing and the apparatus may
  not overrule it. *Partially* present, embedded inside the epigraph
  ADR's rationale; it does not yet stand on its own.

These are not omissions by oversight and not claims of coverage. They
are a recorded residual: known, named, outside monad's current scope
by decision, not by accident. Importing any is a future, deliberate
ADR — the same "inherit by decision, never by drift" rule ADR-0008
applies to a downstream project, applied by monad to its own
parentage.

## Knife-edge

The failure this fences is the *silent* one: a contributor finds a
discipline missing and either assumes monad rejected it, or assumes it
must be covered somewhere and leans on coverage that is not there, or
re-adds it ad hoc with no ADR. All three are one error — treating an
unrecorded scope boundary as a rejection or a guarantee. It is
neither: it is an open, named residual. The thinnest edge is
"partially present": partial embedding is not adoption — do not cite
ADR-0006 as if the standalone human-intuition principle were ratified.

## Alternatives rejected

- **Say nothing; let absence speak.** Rejected: absence is ambiguous
  (rejection or assumed coverage); ADR-0007's logic — unrecorded ⇒
  dismissible — applies to scope, not just provenance.
- **Generalise everything now.** Rejected: undirected, and each
  generalisation is its own decision owed its own ADR; bulk import is
  drift mirrored (ADR-0008's hazard, reversed).
- **Track it as a memory backlog.** Rejected: a scope boundary is a
  structure fact, not a working note; memory has no Chesterton's
  fence (ADR-0001).
- **Claim the ADR-0006 clause as coverage.** Rejected: partial is not
  whole — that is the exact false-coverage failure this ADR prevents.

## Consequences

- The residual is on the record; "why isn't X here?" answers
  "deliberately deferred — not rejected, not covered."
- Importing any item is a new, deliberate ADR; none is imported here.
- Instance of ADR-0001; rests on ADR-0007 and ADR-0008; itself
  epigraphed.
- The originating corpus is not named — monad stays domain-agnostic;
  lineage to a specific parent, where one exists, is recorded on the
  parent's side, not monad's.
