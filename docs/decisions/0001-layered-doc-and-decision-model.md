# 0001 — Adopt the layered documentation & decision model

> "…a fence or gate erected across a road. The more modern type of
> reformer goes gaily up to it and says, 'I don't see the use of
> this; let us clear it away.' To which the more intelligent type of
> reformer will do well to answer: 'If you don't see the use of it, I
> certainly won't let you clear it away. Go away and think. … when
> you can come back and tell me that you do see the use of it, I may
> allow you to destroy it.'"
> — G. K. Chesterton, *The Thing* (1929), "The Drift from
> Domesticity"

Status: **Accepted** — constitutional; ADR-0002/0003/0004 are instances of this model.

Govern the project by four documentation layers with **no overlap**.
Each fact has exactly one home, and the homes do not compete:

- **Spec** records what the design **is** now — current state only, no
  history, no argument.
- **ADR** records a **structure** decision: the choice, the why, the
  rejected alternatives, and supersession. Append-only, one decision
  per file. A separate index carries live status (`Accepted`,
  `Superseded by NNNN`); the ADR bodies stay frozen.
- **Memory** records operational **practice** — how the work is done
  this week, cross-session continuity.
- **Commit message** records what changed in **one** diff.

Two rules make the layering load-bearing rather than aspirational:

**(a) The context-contamination rule.** Rationale and
decision-archaeology — "why this and not that," "this was a false
binary we collapsed," the rejected path — live **only** in an ADR.
The same sentence written into a spec or a source artifact is
contamination: the spec stops being a description of what *is* and
starts being a changelog with opinions, and current-state becomes
unreadable.

**(b) The fence-sign pointer.** An artifact that an ADR governs
carries a single-line reference to that ADR — a pointer, not the
rationale. The reasoning is one resolvable hop away; it is not
inlined, copied, or paraphrased into the artifact body.

An ADR records the decision and the why, **never** the running
procedure — that is Memory's job. The corollary is the load-bearing
one: a practice that lives **only** in Memory has no Chesterton's
fence. There is no frozen statement of why it exists, so a contributor
arriving cold will tidy it away in good faith. Any practice that must
survive that contributor is therefore promoted to an ADR; Memory keeps
only what is safe to lose.

## Knife-edge

The sharp thing a future contributor will get wrong is **collapsing
two layers "for convenience."** It always looks like less
duplication: pasting the rationale next to the code it explains so a
reader need not follow a link; letting the spec carry "we used to do
X, now we do Y" so the history is right there; folding a Memory
practice into prose because writing a numbered ADR feels heavy. Each
is the model failing silently. The discipline is not "write things
down" — every option above writes things down. It is **one home per
fact, and the homes stay disjoint.** The second knife-edge is the
inverse: putting the running procedure *into* the ADR. An ADR that
explains how to perform the task this week will go stale, and a stale
ADR teaches contributors to distrust all of them. The ADR states the
decision and the why; the procedure stays in Memory and is allowed to
change without an amendment.

## Alternatives rejected

- **Everything in the spec.** One living document holding state,
  history, and rationale. Rejected: the spec rots into a changelog.
  Every decision and its reversal accretes, and the answer to "what is
  true right now" becomes an archaeology problem instead of a lookup.
  Current-state and history have opposite update rules and cannot
  share a home.

- **Rationale inline in the affected artifact.** Keep the "why" next
  to the thing it explains. Rejected: this is the
  context-contamination rule's exact failure. The artifact stops being
  a statement of what *is* and becomes argument plus state
  interleaved; readers can no longer trust it as a description, and
  the rationale drifts out of sync with the decision it claims to
  record.

- **Editable / mutable ADRs.** Let an ADR be revised in place when the
  decision changes. Rejected: this destroys the Chesterton's fence.
  The prior reasoning — the thing that tells a future contributor why
  the fence is there — is overwritten by its own replacement.
  Supersession becomes unprovable: there is no frozen earlier text to
  point at, so "this superseded that" is an unverifiable claim.
  Append-only is what makes the archaeology trustworthy.

- **A single bundled "Governance" mega-ADR.** One file holding every
  structural rule. Rejected: it breaks append-only granularity. To
  supersede one clause you must reopen and rewrite a document that
  also contains unrelated, still-valid decisions — so either the live
  decisions get disturbed or the superseded clause cannot be cleanly
  retired. One decision per file is what keeps supersession a local,
  provable operation.

- **Practice-only-in-Memory for load-bearing rules.** Let an important
  rule live solely in the operational practice notes and skip the ADR.
  Rejected: a Memory-only rule has no frozen why. A contributor
  arriving cold sees a practice with no recorded justification,
  reasonably concludes it is incidental, and removes it. The rule's
  natural default is to be tidied away — which is exactly the
  ADR-worthy test, passed hard.

## Consequences

- The `README.md` in this directory is the **practice / how**: the
  operational rules for writing and superseding ADRs. This ADR is the
  frozen **why** behind that practice. The split between them is
  itself an instance of the model.
- ADR-0002, 0003, and 0004 are not independent decisions floating
  beside this one — they are **instances** of this model. Each
  presupposes the layering, the append-only contract, and the
  context-contamination and fence-sign rules defined here.
- Specs and source artifacts stay describable as what-is-now, because
  rationale is structurally barred from them and reachable through a
  pointer instead.
- The boot-loader **only points** at the layers; it never restates a
  rationale. A cold session loads the model by reference without
  reading every ADR, and no layer's content is duplicated into the
  pointer.
- This ADR is constitutional: it is the meta-decision every other ADR
  presupposes. If it is ever superseded, every dependent ADR must be
  re-examined under the replacement model — which is why it is
  recorded once, frozen, and never edited in place.
