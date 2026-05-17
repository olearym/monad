# docs/for-the-human — a register addressed to you, not the apparatus

> "Read not to contradict and confute; nor to believe and take for
> granted; nor to find talk and discourse; but to weigh and consider."
> — Francis Bacon, "Of Studies" (1625)

This directory is **not** one of the four layers (ADR-0001). It is a
fenced register of **teaching** — one human forming another in a
craft. The frozen *why* is
[ADR-0010](../decisions/0010-for-the-human-register.md); this file is
the *how*.

## What lives here

Inherited correspondence: authored teaching, kept **byte-verbatim**,
brought in whole because for teaching, abstraction is the loss — strip
the cases and only an empty shell remains. Currently:

- `agent-discipline.md` — delivering intent, not script, when you can
  see what the principal cannot.
- `principal-discipline.md` — writing briefs that constrain the
  outcome without scripting the work.

## The rules (the fence)

- **Never cite it as ground.** No agent, check, ADR, or spec may
  invoke a document here as authority for a decision. Teaching forms
  judgement; it does not adjudicate. The instant one is cited as
  ground, the fence has failed — that is ADR-0001 contamination
  arriving through the teaching door.
- **Read it for formation, not authority.** Per the epigraph: not to
  take for granted, not to find talk — to weigh and consider. You
  carry it into the work as judgement, not as a clause you point at.
- **The body is verbatim; the masthead is monad's.** Each file opens
  with a monad masthead — one verified epigraph (ADR-0006) — then a
  visible delimiter (a rule and an HTML-comment band that says so).
  **Everything below the delimiter is the inherited text, unedited**,
  including its own opening slogan and its references to the moment it
  was written. monad never edits the inherited body; it only frames
  it. If you cannot tell the frame from the inherited text, treat
  that as a defect — the delimiter is the verbatim guarantee made
  checkable (ADR-0010).
- **Provenance is recorded, not inferred.** Each masthead epigraph's
  source and verification status is in
  [`../spec/epigraphs.md`](../spec/epigraphs.md) (ADR-0007), recorded
  as a *frame over inherited correspondence* — never as if the quote
  were the inherited author's. The originating corpus is not named
  here; monad stays domain-agnostic (ADR-0009).

## Adding to this register

A new piece of inherited teaching enters only by a deliberate ADR
(ADR-0009/0008: one decision at a time, never a batch), framed by the
same mechanism, its epigraph verified to the same bar as any claim
(ADR-0006/0003), its provenance recorded in the ledger.
