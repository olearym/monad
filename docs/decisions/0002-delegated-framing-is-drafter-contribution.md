# 0002 — Delegated/relayed framing is the drafter's contribution; joint review before acceptance

> "A beginning is the time for taking the most delicate care that
> the balances are correct."
> — *from "Manual of Muad'Dib" by the Princess Irulan* (Frank
> Herbert, *Dune*, 1965)

Status: **Accepted** — instance of ADR-0001; pairs with ADR-0004 (fan-out) and rests on ADR-0003 (verified-work).

When work is delegated — to a sub-agent, a tool, or any relay — what
comes back is not only retrieved facts. It is also analysis,
synthesis, and framing: a way of carving the problem, a choice of
which observations to foreground, a confident-sounding conclusion. The
decision here governs the *status* of that returned framing.

Any analysis, synthesis, or framing produced by a sub-agent, a tool,
or a relay is the **drafter's contribution**. It is not the
principal's voice, and it is not fact by virtue of having been
relayed. It must be surfaced explicitly *as a draft*, attributed
honestly — distinguishing observed fact from drafter synthesis — and
put through joint review before it is accepted, merged into a
canonical artifact, or spoken in the principal's voice.

Sub-agents and relays are *other instances*: peers whose output is
reviewed, never the principal. Recognitions and decisions belong to
the principal. Synthesis and framing belong to the drafter and are
adopted only on the principal's explicit direction. The relay carries
the draft to the table; it does not seat it.

## Knife-edge

The failure mode is **silent**. Relayed framing arrives already
phrased as a first-party finding; it reads as the drafter's own
considered analysis, or worse, as the principal's. Nothing in the
text announces "this was synthesized elsewhere and not yet reviewed."
The natural default — pass it through, speak it as one's own, let its
fluency stand in for scrutiny — *is* the violation. There is no
gradient warning you off it. That is precisely why the rule cannot be
a disposition to be careful: the draft status and the honest
attribution must be made **explicit and frozen** at every relay
boundary, because the moment they are left implicit the breach has
already happened and looks identical to compliance.

## Alternatives rejected

- **Launder relayed output as first-party analysis.** Presenting a
  sub-agent's framing as one's own erases the review boundary. The
  reviewer can no longer tell what was scrutinized from what was
  merely forwarded, and the principal inherits conclusions no one
  owns. Rejected: it destroys the accountability the whole governance
  model depends on.

- **Auto-accept sub-agent results because they read confidently.**
  Fluency is a property of the generator, not of correctness. A
  well-formed paragraph is the cheapest thing a relay produces.
  Treating confidence as a pass criterion selects for persuasive
  output over true output. Rejected: it optimizes the wrong variable.

- **Treat a fluent relay as verification.** A relay restating a
  conclusion is not an independent check of it; it is the same claim
  in new words. Verification is a machine-checkable outcome (ADR-0003),
  not a second narration. Rejected: it confuses transmission with
  confirmation.

- **Attribute drafter synthesis to the principal to give it weight.**
  Borrowing the principal's authority for un-reviewed framing
  manufactures consensus that was never given and forecloses the
  review that would test it. Rejected: it inverts the rule —
  recognitions are the principal's, framing is the drafter's, and
  the direction of attribution must never run the other way.

## Consequences

Honest attribution is the operational form of this decision: every
relayed contribution is marked as a draft and split into observed
fact versus drafter synthesis at the point it crosses back. This is
the rule the ADR-0004 review meeting exists to enforce — parallel
drafts return through quarantine precisely because their framing is
drafter contribution, not graduated truth, until a consolidated
review accepts it. It rests on ADR-0003: a relay's restatement is
never the verification, only a draft awaiting one. Under ADR-0001
this is an instance of the layer split — the draft is not yet Spec,
its acceptance is a decision, and only the principal's explicit
direction moves it across that line.
