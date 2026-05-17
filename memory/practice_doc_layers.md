# Practice — layered doc & decision model

Fence-sign: docs/decisions/0001-layered-doc-and-decision-model.md — that ADR holds the why; this file is the how.

## Where a fact goes (decide before writing)

- "What the design **is** now" → Spec. No history, no argument.
- "Why this and not that" / rejected path / supersession → ADR.
- "How we work this week" / cross-session continuity → Memory.
- "What changed in this one diff" → commit message.
- One home per fact. If you are about to write the same fact in two
  layers, stop — pick one and link.

## Writing or superseding an ADR

1. One decision per file. Never bundle decisions — you cannot
   supersede one clause later without rewriting the rest.
2. New ADR for a structure decision: next number, body states the
   decision + why + alternatives rejected.
3. Append-only. Never edit an accepted ADR body. To reverse: write a
   *new* ADR headed `Supersedes NNNN`; mark the old one
   `Superseded by NNNN` in the index only — leave its body frozen.
4. Update the `## Index` in docs/decisions/README.md with the new
   line.

## Fence-sign pointer (on every artifact an ADR governs)

- Add exactly one line pointing to the ADR (a path/reference, not the
  reasoning). Format: a single resolvable hop.
- Never paste, paraphrase, or summarize the ADR's rationale into the
  artifact body — that is context-contamination.

## At the boundary — refuse these "convenience" moves

- Rationale next to the code/spec it explains → keep it in the ADR;
  leave the fence-sign pointer only.
- Spec carrying "we used to do X, now Y" → strip history; spec is
  current-state only.
- Folding a Memory practice into prose to skip writing an ADR → if the
  rule would be tidied away by someone who does not know why it
  exists, it is ADR-worthy: write the ADR.
- Running procedure written *into* an ADR → move it here; the ADR
  states the decision, not the week's steps.
