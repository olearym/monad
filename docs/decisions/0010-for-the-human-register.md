# 0010 — A fenced human-addressed register (`docs/for-the-human/`): inherited teaching, framed not mutated

> "I am glad to learn in order that I may teach."
> — Seneca, *Epistulae Morales* VI, trans. R. M. Gummere (Loeb)

Status: **Accepted** — instance of ADR-0001 (0001 declaring its own
non-layer carve-out); ADR-0006 stays universal (no carve-out
exception); begins discharging the ADR-0009 residual, by decision,
one register at a time (not batch).

monad's four layers (ADR-0001) are what the *apparatus* runs on. This
template also carries a different kind of document that is not for the
apparatus at all: **teaching** — one human forming another in a
craft, narrative as the payload. It is not Spec, ADR, Memory, or
Commit. It is admitted as a deliberately fenced register,
`docs/for-the-human/`, and ADR-0001 itself draws the fence: this is
the carve-out 0001 makes for the kind of object that is *not* a
layer. Its defining property is its address — a document there is, by
its location, addressed to the person, not the apparatus.

From that address, the fence:

- **Non-normative. Never citable as ground.** No agent, check, or
  later ADR may cite a for-the-human document as authority for a
  decision. Teaching forms judgement; it does not adjudicate.
- **Verbatim body.** Inherited correspondence enters byte-verbatim —
  including its own authorial slogans and its situated references to
  the moment it was written (a dated letter may reference its world;
  that is what makes it correspondence, not a spec). monad never
  edits the inherited text.
- **Epigraph is a frame, not an edit (ADR-0006 universal).** ADR-0006
  binds these too — no exception. The verified epigraph attaches as a
  **demarcated masthead prepended above** the body, never inserted
  into it. A single visible delimiter separates monad's frame from
  the inherited correspondence; the verbatim guarantee attaches to
  everything below the delimiter; the masthead above it is monad's,
  explicitly not part of the inherited text. The author's own opening
  slogan stays the first line of the body, untouched — two quotes,
  two roles, no conflict.

Inaugural contents: `agent-discipline.md` and `principal-discipline.md`,
verbatim under this register — the fuller teaching of two disciplines
ADR-0009 recorded as residual. Admitting them here discharges part of
that residual by deliberate decision, one register at a time, never
batch. Each carries its own verified masthead epigraph (ADR-0006),
matched to its subject.

## Knife-edge

The register dies the instant teaching is read as law. Two shapes.
(1) An agent cites a for-the-human essay as ground ("the discipline
doc says, therefore…") — the fifth-layer trap arriving through the
teaching door; the address on the envelope is the test (it says *for
the human*, not *for the apparatus to invoke*). (2) The masthead/body
delimiter blurs and a reader can no longer tell monad's frame from
the inherited verbatim — then "verbatim" is an unverifiable claim and
the inheritance is silently editable. The delimiter is load-bearing:
it is the verbatim guarantee made checkable.

## Alternatives rejected

- **A fifth governance layer for "reference material."** Rejected:
  the layer-proliferation ADR-0001 forbids, and
  reference-that-is-secretly-normative is the exact trap. The
  register is non-governance, non-normative, addressed to the human —
  not a home for facts the apparatus runs on.
- **Generalise the essays into terse ADRs.** Rejected: for teaching,
  abstraction is the contamination — strip the cases and you get the
  "empty shell" the principal-discipline essay itself names as
  failure. This is the one register where ADR-0009's "generalise,
  don't relocate" inverts: teaching is relocated whole, by decision,
  *because* generalising destroys it.
- **Exempt the register from ADR-0006 (Fork-1).** Rejected by
  principal decision: ADR-0006 stays universal; the non-mutating
  frame satisfies both the mandate and verbatim — a cleaner
  constitution than any exception.
- **Record the epigraph only in the ledger, body offstage
  (Fork-2).** Rejected: still imposes monad's apparatus onto authored
  correspondence at one remove; the demarcated masthead is the honest
  construction — monad speaks in its frame, not about the letter from
  offstage.

## Consequences

- `docs/for-the-human/` exists; `for-the-human/README.md` is its
  fence doc (own verified epigraph per ADR-0006; states the
  non-normative / never-cite / verbatim / delimiter rules
  operationally — the *how*; this ADR is the frozen *why*).
- The two essays are copied verbatim with a demarcated monad masthead
  epigraph each; bodies (authorial slogans, situated references)
  untouched below the delimiter; byte-verbatim verified by
  concatenation of the source, not transcription.
- ADR-0006 is unchanged and unscoped — it binds the register; this
  ADR specifies the *attachment mechanism* (framed, not mutated), not
  an exception.
- The ledger (ADR-0007) records each framed epigraph honestly as a
  "monad masthead frame over inherited verbatim correspondence" —
  never implying the quote is the author's; the originating corpus is
  not named (ADR-0009; monad stays domain-agnostic).
- The uncaptured-human principle is **not** admitted here — it is a
  *stance*, not a lesson; it becomes Memory practice under its own
  later ADR, incident left in the parent (a separate deliberate
  decision; ADR-0009/0008: one at a time).
- Instance of ADR-0001; itself epigraphed.
