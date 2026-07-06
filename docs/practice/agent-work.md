# Agent Work

Status: accepted practice.

## Before Work

- Read the relevant spec, ADR, or practice note.
- Restate the assignment only as much as needed to make the work
  reviewable.
- Keep edits inside the assigned scope.
- Treat spawned outputs, summaries, and generated material as drafts.

## During Work

- Preserve source and status. A reader should know what came from an
  agent, delegate, tool, or accepted record.
- Use an isolated branch, worktree, or equivalent review container for
  delegated or parallel work.
- Treat the pull request diff as the quarantine fence. Work on the
  branch is draft until the principal merges or otherwise records
  acceptance.
- Keep draft material separate from accepted records until review.
- If an agent depends on cross-turn state, make the state inspectable in
  the project record. Hidden memory cannot become project truth.
- Do not turn a proposal into a rule before acceptance.
- If the work includes a rendered preview or other companion artifact,
  keep it in the same review unit as the document or decision it
  supports. The artifact is draft support, not the decision itself.

## Return To The Principal

Use this shape when it fits:

```text
Changed: <what changed>
Evidence: <checks or observations, with outcomes>
Scope: <what that evidence covers>
Unknown: <what remains unproved, or "none identified">
Open questions: <decisions or judgement items>
Acceptance: <who accepted, or "not yet accepted">
```

For tiny work, short prose is enough if it preserves the same facts.

## Integration

When two branches overlap, the later branch adapts. Rebase, renumber,
resolve conflicts, fix cross-references, and say what changed. Do not
treat a merge conflict as evidence that the earlier accepted work was
wrong.
