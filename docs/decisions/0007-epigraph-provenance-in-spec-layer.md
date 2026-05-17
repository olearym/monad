# 0007 — Epigraph provenance is recorded as Spec-layer current-state, not left in quarantine

> "What can be asserted without evidence can also be dismissed
> without evidence."
> — Christopher Hitchens, "Mommie Dearest," *Slate* (2003)

Status: **Accepted** — extends ADR-0006; an instance of ADR-0005
(Spec-layer current-state); ADR-0004's quarantine is explicitly *not*
a provenance store.

ADR-0006 requires every epigraph to be verified to the project's bar.
Verification that is performed but not *recorded* is, by this ADR's
own epigraph, dismissible — a future reader cannot tell a checked
quote from an unchecked one. So the provenance of every epigraph is
recorded, and it has exactly one home.

The provenance record is **current-state fact**: which epigraph each
artifact bears, its exact source (author, work, year, locator), the
verification status, and the honest flags (ellipsis, in-world
attribution, non-pinned locator, non-contiguous fragments). That is
the Spec layer. It lives in `docs/spec/epigraphs.md`: one row per
artifact, rationale-free, fence-signed to ADR-0006, maintained under
ADR-0005's same-change discipline — the row is rewritten in the same
change that alters an epigraph, never in a later pass.

The research drafts that produced the candidates are quarantine
(ADR-0004): transient working material. Their verified content is
*distilled* into the Spec ledger, and the scratch is then discarded.
Quarantine is never the provenance store; a store that lives in
scratch is lost the moment scratch is cleared — which is the failure
this ADR fences.

## Knife-edge

The ledger records *facts about the quotes*, never the *reasoning*
for choosing them. Why a given line was chosen is ADR-0006 and the
decision record; a ledger row that argues its choice is the ADR-0001
contamination, one layer over. "Recorded" means *in the Spec ledger* —
not "still sitting in `review-pending/`." Scratch that is kept "to be
safe" has already become an unowned second store; the fence holds only
if the scratch is distilled and then actually discarded. The thinnest
edge: the ledger must stay a current-state register, not drift into a
second decision log.

## Alternatives rejected

- **Commit the scratch as the store.** Makes transient quarantine
  permanent and load-bearing — exactly what ADR-0004 forbids. The
  store would carry `DRAFT — NOT ACCEPTED` headers and the unedited
  shape of working notes. Rejected.
- **Discard provenance entirely.** Loses the evidence that the
  most-read lines in the project were verified — ADR-0003's failure at
  maximum visibility. Rejected: verification unrecorded is
  verification dismissible (this ADR's epigraph).
- **Put the ledger inside an ADR.** Data in an ADR body is the
  ADR-0001 contamination; the ADR decides, the Spec records. Rejected.
- **Keep it in `memory/`.** Provenance is not "how we work" — it is a
  current-state fact about specific artifacts. Memory holds the
  practice (`practice_epigraph.md`); the ledger is Spec. Rejected.

## Consequences

- `docs/spec/epigraphs.md` is created as the single provenance home —
  one row per epigraphed artifact (this ADR included), rationale-free,
  fence-signed to ADR-0006, maintained same-change per ADR-0005.
- `memory/practice_epigraph.md` gains a pointer: provenance is
  recorded in the Spec ledger (the how points at the home; the why is
  here).
- The `review-pending/` research drafts are distilled into the ledger
  and discarded; `review-pending/README.md` (the quarantine's own
  scaffold doc) stays.
- This ADR extends ADR-0006, is an instance of ADR-0005's spec
  discipline, and is itself epigraphed — the practice applied to its
  own masthead.
