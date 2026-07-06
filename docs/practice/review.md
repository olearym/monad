# Review

Status: accepted practice.

## Review Outcomes

Review should end with one of these outcomes:

- accepted;
- rejected;
- deferred;
- accepted with known-open items explicitly named;
- redirected for more work.

Accepted means the principal accepts the work under the project rules.
It does not mean no risk remains.

For branch-based work, the normal acceptance act is the principal's
merge. Checks, approvals, and automation can supply evidence, but they
do not accept the work by themselves.

## Pull Request Review

Treat the pull request as the review room:

- read the diff and any companion artifacts together;
- check whether draft status, evidence, scope, unknowns, and known-open
  items are visible;
- confirm the branch does not rely on private or unreviewable context;
- decide whether to accept, reject, defer, or redirect;
- merge only when the principal accepts the work.

If multiple branches interact, review integration explicitly. The
integrator is responsible for rebase, renumbering, conflict resolution,
and cross-reference repair before the result becomes accepted.

## Known-Open Items

Known-open is not clean.

Track:

- the item;
- why it remains open;
- who can accept the risk or close it;
- what evidence would close it;
- whether it blocks acceptance.

## Human Pause

If the principal says something is wrong and the apparatus cannot yet
state the problem, pause closure.

Do:

- name the signal as human judgement required;
- preserve what the checks did and did not show;
- ask what smaller evidence, framing, or review would help;
- wait for the principal to accept, redirect, or close the signal.

Do not:

- argue that local checks settle the concern;
- convert the signal into a fake deterministic failure;
- bury the pause in a general caveat.

## Review Request Shape

```text
Question: <what needs acceptance or judgement>
Draft material: <what is being reviewed>
Evidence: <observations and checks>
Known-open: <items still open>
Human judgement: <items tools cannot decide>
Suggested decision: <accept, reject, defer, or redirect>
```
