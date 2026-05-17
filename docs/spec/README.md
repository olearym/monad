# docs/spec — the Spec layer

> "Now, here, you see, it takes all the running you can do, to keep
> in the *same* place."
> — Lewis Carroll, *Through the Looking-Glass* (1871), ch. II

The living description of what the system **is** now. This directory
is the instantiated Spec layer; the frozen *why* it works this way is
[ADR-0005](../decisions/0005-spec-layer-instantiated.md) (which
instantiates ADR-0001's Spec layer).

## What goes here

- One current-state document per subsystem or concern
  (`docs/spec/<concern>.md`) — not one monolithic file.
- Each spec describes **what is true right now**. At project start,
  the first spec is the target is-now even before anything is built.
- Each spec carries a one-line **fence-sign pointer** to the ADR(s)
  that shaped it — a reference, never the rationale.

## The rules (current-state only)

- **No rationale.** Never write "because," "in order to," "we chose X
  over Y." That is context-contamination — it belongs in an ADR; the
  spec carries only the pointer.
- **No history.** Never write "we used to do X, now Y." History is the
  ADR (supersession) and the commit trail. The spec is *now*.
- **Updated in the same change.** A spec is rewritten in the same
  change that alters the behaviour or structure it describes — never
  in a later docs pass. Between the change and the pass, a stale spec
  is a confident lie.
- **Gated like any artifact.** The consistency check and tests ship
  with the change that touches a spec (see ADR-0003 / the change loop).

## What this is not

- Not a design doc — a design doc argues *why*; that is an ADR.
- Not a changelog — change history is commits and ADR supersession.
- Not a roadmap — future intent is not current state; only the
  project-start "target is-now" exception applies, and it is replaced
  by reality as soon as reality exists.

Operational how (the steps you actually run):
[`memory/practice_spec.md`](../../memory/practice_spec.md).
