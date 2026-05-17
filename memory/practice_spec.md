# Practice — the Spec layer (current-state docs)

Fence-sign: docs/decisions/0005-spec-layer-instantiated.md — that ADR
holds the why; this file is the how.

## When you change behaviour or structure

In the **same change** (not a later pass):

1. Open the relevant `docs/spec/<concern>.md` (create it if the
   concern has no spec yet).
2. Rewrite it to the new is-now. Describe what is true *after* this
   change as if it were always so — no "now," no "changed to."
3. If a structural fork drove the change, it has an ADR; add/keep the
   one-line fence-sign pointer to that ADR. Do not write the reason
   in the spec.
4. Gate it with everything else: tests + `python3 tools/rot_check.py`,
   then the scoped commit. The spec edit ships *with* the code, never
   after.

## Strip on sight (refuse these in a spec)

- "because" / "in order to" / "we chose X over Y" → move to the ADR;
  leave only the pointer.
- "we used to / previously / now / changed from" → delete; the spec is
  the present tense of what-is.
- A future plan or aspiration → not current state; keep it out (the
  only exception: the project-start target is-now, replaced by reality
  as soon as reality exists).

## At project start

- Write the first `docs/spec/<concern>.md` as the target is-now even
  with nothing built. Fence-sign it to the project's founding ADR.
- One current-state doc per subsystem/concern — never one monolith.

## Rule of thumb

If a sentence would still be true after the next change, it is spec.
If it explains a choice or records a transition, it is not — it is an
ADR or a commit message. A spec that reads as current but is not is
the silent failure; updating it in the same change is the only guard.
