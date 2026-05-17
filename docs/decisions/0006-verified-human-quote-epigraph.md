# 0006 — Every README, CLAUDE.md, and ADR carries one verified human-quote epigraph

> "Every civilization must contend with an unconscious force which
> can block, betray or countermand almost any conscious intention of
> the collectivity."
> — *Tleilaxu Theorem (unproven)*, Frank Herbert, *Dune Messiah*
> (1969), ch. 3 epigraph

Status: **Accepted** — instance of ADR-0001; rests on ADR-0003; its
selection mechanism mirrors ADR-0002/0004.

Every README, every CLAUDE.md, and every ADR carries exactly one human
quote as an epigraph: a single line holding the essence of what that
artifact says. The quote is verified to the same bar as any other
claim in the project (ADR-0003); an unverified or misattributed
epigraph is the fabrication failure wearing the masthead, and is not
permitted. "No verified quote fits this artifact yet" is an
acceptable, recorded state — an honest blank, never a fabricated fill.

Three things are true of the epigraph at once, and the decision rests
on all three together:

- **It fences the disposition.** The project already fences
  load-bearing *decisions* (ADR-0001): the recorded *why* is what
  stops a cold contributor tearing out a structure they do not
  understand. But an artifact also has an unwritten *spirit* — the
  thing it is for, beneath the prose — and that spirit has no fence.
  An optimizer improving the text clause by clause sands it off
  without ever deciding to, because nothing froze it. The epigraph is
  the fence sign for the spirit: one line a future contributor cannot
  edit away without noticing they are stepping over something.

- **What it fences is felt judgement.** The essence an artifact
  protects is not derivable from the artifact; it is *recognized*. The
  apparatus can generate, search, and verify candidate lines; it
  cannot decide which one rings true — that is the principal's, and it
  is first-class. The apparatus supplies only verified candidates; the
  principal recognizes the one that carries the essence; that
  recognition is not overruled by the apparatus, by fluency, or by how
  well a quote argues. The epigraph is the one sanctioned place in the
  project where an irreducibly felt judgement is load-bearing — and it
  is load-bearing as a *pointer to the centre*, never as a premise.

- **It functions as the kernel.** Operationally the epigraph is the
  lowest-resolution, highest-fidelity load a reader can take: the
  two-second compression a cold reader holds before the prose, and the
  thing they re-feel when the prose grows long. It compresses the
  *subject*, never the *argument*.

The selection mechanism *is* this rationale enacted: candidates are
supplied, verified, and surfaced as drafts; the principal accepts one
on resonance; nothing is seated by the apparatus (ADR-0002, ADR-0004).
The decision describes itself in its own making.

## Knife-edge

An epigraph is not rationale, and the boundary is exact: **it
indicates; it does not adjudicate.** It points at the felt centre of
the artifact; it never argues the artifact's case and is never citable
as ground for anything. The mechanical test: if a sentence elsewhere
leans on the epigraph as a premise ("as the epigraph says,
therefore…"), the contamination has already happened — strip it; the
epigraph carries no load but resonance. Two corollaries: it compresses
the *subject*, never the *argument* (an epigraph that states the
reasoning is the ADR-0001 failure at the masthead); and the sign
points at the fence — it is not the fence's blueprint (the spirit it
guards is recognized through it, never specified by it). The thinnest
edge is the disposition claim's: "fence the disposition" must never
become "write the disposition down here." It does not. The disposition
stays unwritten; the epigraph only marks that it exists and must not
be sanded away.

## Alternatives rejected

- **No epigraphs.** The artifact's spirit stays unfenced; an optimizer
  erodes it invisibly. Rejected: the project fences decisions for
  exactly this reason, and the spirit is no less load-bearing.
- **Any one framing alone.** Recognition-only reads as mysticism
  without the kernel function to ground what the line *does*.
  Kernel-only under-claims — it makes the epigraph a UX affordance and
  loses that the judgement is the principal's and not overruled.
  Disposition-fence-only has the thinnest contamination boundary
  unless recognition pins *what* is fenced (felt essence, not
  argument) and the kernel pins *how* it works (compression, not
  premise). The three are one rationale; none is sufficient severed
  from the others.
- **An unverified or "close enough" quote.** The masthead is the
  most-read line; a fabricated or misattributed one is ADR-0003's
  failure at maximum visibility. Rejected: same bar as any claim; the
  well-known misattribution traps are assumed hostile; "no verified
  quote" is preferred to a pretty wrong one.
- **The epigraph as argument.** Letting the quote carry reasoning
  makes it a second home for the *why* — the ADR-0001 contamination.
  Rejected by the knife-edge: indicates, never adjudicates.

## Consequences

- Every README, CLAUDE.md, and ADR (this one included) carries one
  verified epigraph; the verification is bound to ADR-0003, including
  the misattribution traps and the honest-blank state.
- The operational placement and format — where the line sits, the
  blockquote form, an in-world attribution reproduced exactly *plus* a
  separate real-world citation, the locator-honesty rule, an honest
  bracketed ellipsis for non-contiguous verbatim fragments (never
  smoothed) — is running procedure, not decision. It lives in
  `memory/practice_epigraph.md`, fence-signed back here, not in this
  ADR (ADR-0001: the ADR holds the why, Memory holds the how).
- This is an instance of ADR-0001 and is itself epigraphed,
  demonstrating the practice on its own masthead. It rests on ADR-0003
  and its selection mechanism mirrors ADR-0002/0004.
- Inheritance note (this is a domain-agnostic template): the "felt
  judgement is the principal's and not overruled" claim is a
  governance default a downstream adopter inherits. It is supersedable
  by that adopter's own ADR, like any inherited decision — but it is a
  real, load-bearing default, recorded here so it is inherited
  knowingly, not by drift.
- Alternate epigraph for this ADR, recorded not used: Polanyi, *The
  Tacit Dimension* (1966, p. 4) — "We can know more than we can tell."
