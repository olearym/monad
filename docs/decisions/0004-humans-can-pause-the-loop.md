# ADR-0004: Humans Can Pause The Loop

Status: accepted.

> "It is this above all that is sacred in every human being."
>
> - Simone Weil, "Human Personality" / *La Personne et le sacre*
>   (1943), trans. Richard Rees.

## Context

A governance loop can look locally sound while still missing something
the human principal can feel but cannot yet state. Monad needs a way to
stop closure without forcing that signal into premature criteria.

## Decision

When the human principal recognizes an uncaptured wrongness-signal, the
loop pauses.

The apparatus may not close over that signal by declaring its own checks
sufficient. The signal is surfaced, preserved, and worked until the
principal accepts, redirects, or closes it.

## Requirements

- Unstateability is not absence.
- Local soundness does not overrule the principal's unresolved signal.
- The pause is not a pass/fail checklist.
- Reports must name the signal as human judgement required when no
  better evidence label exists.

## Rejected

- Treating a human pause as a tool failure.
- Treating the pause as veto theater with no record.
- Letting a script or agent close the issue by confidence.

## Consequences

Monad protects the human acceptance boundary even when the system cannot
yet represent the concern. Practice guidance lives in
`docs/practice/review.md`.
