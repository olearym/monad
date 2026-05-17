# 0005 — The Spec layer is instantiated: current-state docs in `docs/spec/`, rationale by fence-sign pointer

> "A lie which is half a truth is ever the blackest of lies."
> — Alfred, Lord Tennyson, "The Grandmother" (1864), st. VIII

Status: **Accepted** — instance of ADR-0001 (it instantiates the Spec layer ADR-0001 names but did not scaffold); rests on ADR-0003 and ADR-0004.

ADR-0001 defines the Spec layer — "what the design **is** now, current
state only, no history, no argument" — but the template named it
without giving it a home. A builder starting a project therefore had
no instantiated place for current-state, and would invent an ad-hoc
one. This ADR makes the layer real.

Specs live in `docs/spec/`, as living current-state documents:

- One current-state document per subsystem or concern — not one
  monolithic `SPEC.md`. Distinct subsystems have independent update
  rhythms; the same one-thing-per-file logic that governs ADRs governs
  specs.
- A spec is continuously rewritten to match reality. It is updated in
  the **same change** that alters the behaviour or structure it
  describes — never in a later "docs pass."
- A spec carries **no rationale and no history**. A structural choice
  that shapes the spec is recorded as an ADR; the spec carries only a
  one-line **fence-sign pointer** to that ADR. The reasoning is one
  resolvable hop away, never inlined.
- A spec is gated like any artifact: the consistency check and tests
  ship with the change that touches it (ADR-0003).

At project start the first spec is written as the target is-now even
when nothing is built yet — it is the builder's always-current map,
with a fence-sign pointer to the project's founding ADR.

## Knife-edge

A spec's failure mode is **staleness that looks like truth**: an
un-updated spec reads exactly like a current one, and nothing in it
announces that reality has moved on. The only defence is updating it
in the same change that moves reality — a later docs pass is the
breach, because between the change and the pass the spec is a
confident lie. The second knife-edge is the inverse pull: explaining
*why* in the spec ("we did X because Y," "this replaced Z"). That is
the context-contamination rule's exact failure — the spec stops being
a description of what *is* and becomes argument plus state. The spec
states what-is; the pointer carries the reader to the why.

## Alternatives rejected

- **Name the Spec layer but never scaffold it (status quo).** Rejected:
  the layer stays aspirational exactly where a builder first needs it.
  Each project invents its own current-state home, and the model's
  promise — one home per fact — fails at the on-ramp.
- **Let the spec carry its own rationale and history "for
  convenience."** Rejected: this is the context-contamination failure.
  Current-state and rationale have opposite update rules; once mixed,
  the spec can no longer be trusted as a description and the rationale
  drifts from the decision it claims to record.
- **One monolithic `SPEC.md`.** Rejected: distinct subsystems change on
  distinct rhythms; a single file forces unrelated current-state to
  move together, making "what is true for subsystem A right now" an
  archaeology problem. One current-state doc per concern keeps reads
  and writes local.
- **Spec as the source of truth for decisions (skip the ADR).**
  Rejected: rationale would then live in the mutable spec with no
  Chesterton's fence — precisely what ADR-0001 forbids. The spec
  records the shape a decision produced, not the decision.

## Consequences

- `docs/spec/` and its `README.md` are the **practice / how** of the
  Spec layer (what it is, how it stays is-now). This ADR is the frozen
  **why**. The split is itself an instance of ADR-0001.
- `memory/practice_spec.md` carries the operational steps with a
  one-line fence-sign pointer back here.
- The root `README.md` "Start a new project" on-ramp sequences the
  first spec into the build loop, so a builder's quickstart is
  explicit rather than reconstructed.
- This ADR instantiates ADR-0001's Spec layer and presupposes it; it
  rests on ADR-0003 (a spec change is gated like any change) and
  ADR-0004 (parallel spec work is quarantined and graduates only at
  the consolidated review).
