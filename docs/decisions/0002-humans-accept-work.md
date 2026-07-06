# ADR-0002: Humans Accept Work

Status: accepted.

> "A beginning is the time for taking the most delicate care that the
> balances are correct."
>
> - Frank Herbert, *Dune* (1965), "Manual of Muad'Dib" epigraph.

## Context

Agents can draft, inspect, implement, summarize, test, and recommend.
Tools can produce useful evidence. None of those acts should silently
become acceptance.

## Decision

Humans accept work.

An agent, tool, model, script, check, summary, or delegated reviewer may
support acceptance, but it does not accept work on behalf of the human
principal unless a human has made that exact authority explicit under an
auditable rule.

## Requirements

- Draft work must stay distinguishable from accepted work.
- Completion reports must say whether human acceptance has happened.
- Machine checks may be required evidence, but they are not acceptance.
- Automated signals may gain stronger authority only through recorded
  evidence at accepted maturity stages.

## Rejected

- Treating "tests passed" as acceptance.
- Treating fluent agent synthesis as the principal's voice.
- Treating delegated review as accepted fact without human review.

## Consequences

Monad can use agents aggressively without giving up accountability. The
record must show who accepted the work, or that the work is still draft.
