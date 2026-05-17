# 0008 — Start from monad by template or copy, never fork; governance is inherited by deliberate ADR, never by merge

> "What from your fathers' heritage is lent,
> Earn it anew, to really possess it!"
> — Johann Wolfgang von Goethe, *Faust* I (1808), ll. 682–683,
> trans. Bayard Taylor

Status: **Accepted** — instance of ADR-0001; rests on ADR-0004
(acceptance is explicit, never drift); pairs with ADR-0007 (descent
is recorded).

A project adopts monad by taking its files and starting a fresh
history — GitHub "Use this template," or copy + re-init git — **never
by forking**. monad's `docs/decisions/0001–00NN` are the inherited
constitution and are kept as-is; the project's own decisions begin at
the next free number. The descent is recorded: the project's first
ADR is an upstream-lineage record citing `monad@<commit>` — ADR-0007
applied by the project to itself. There is no sanctioned path that
pulls later monad changes automatically. To adopt a subsequent monad
improvement, a maintainer reads monad's new or changed ADR, decides,
and writes their own adopting or superseding ADR. Governance enters a
project the way it moves within one: by a decision someone makes and
records, never by a merge that happens to them.

## Knife-edge

"Fork" looks like the helpful choice — it keeps an upstream you can
pull from. That convenience *is* the hazard: `git merge upstream`
makes a governance change something that happened *to* you, unread
and unratified — drift by default, the exact failure ADR-0001 and
ADR-0004 exist to stop. The line is sharp: **files may be inherited;
decisions may not be merged.** A fork also drags monad's own commit
history in as the project's, conflating the template's evolution with
the project's. Severing history is correct here; losing the lineage
record is not — hence the upstream-lineage ADR. The thinnest edge is
"just this once, pull the upstream fix": there is no just-once; the
sanctioned act is always read → decide → write the ADR.

## Alternatives rejected

- **Fork.** Keeps a live upstream that invites merge-adoption of
  governance — drift, not decision; and conflates template history
  with project history. Rejected.
- **Copy + re-init, lineage unrecorded** (the prior README
  instruction). Clean start but severs provenance entirely —
  self-contradictory for a template whose ADR-0007 is "record
  provenance or it is dismissible." Rejected: keep the clean start,
  add the lineage ADR.
- **A supported upstream-pull path** (a tracked `upstream` remote and
  periodic merge). Optimises propagation speed at the cost of the one
  thing the model protects — that every governance change is
  explicitly accepted. Rejected on principle, not ergonomics.
- **Fork solely for the lineage link.** GitHub's "generated from"
  relation plus the upstream-lineage ADR record descent without a
  mergeable remote. The link does not require the hazard. Rejected.

## Consequences

- The README on-ramp instructs "Use this template" / copy + re-init,
  never fork; an early step records the upstream-lineage ADR to
  `monad@<commit>`.
- Adopting later monad changes is a documented human act (read →
  decide → adopting or superseding ADR); no `upstream` remote is
  sanctioned.
- The monad repository is marked a GitHub template repository so
  "Use this template" exists.
- Instance of ADR-0001; rests on ADR-0004; pairs with ADR-0007 (the
  downstream lineage ADR is ADR-0007 applied to the project itself).
  Itself epigraphed.
