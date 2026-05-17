# 0004 — Independent work fans out to parallel drafts in quarantine; nothing graduates without a consolidated review

> "Looked at from one side, the wall enclosed a barren sixty-acre
> field… Looked at from the other side, the wall enclosed Anarres:
> the whole planet … in quarantine."
> — Ursula K. Le Guin, *The Dispossessed* (1974), ch. 1

Status: **Accepted** — instance of ADR-0001; enforced at the review by ADR-0002 (delegated framing is drafter contribution) and ADR-0003 (verified-work).

Independent workstreams may be dispatched to parallel agents to compress
wall-clock time. Throughput is a real constraint; serializing every draft
through one writer wastes the parallelism that is available. But speed
buys nothing if it bypasses the gate that makes delegated work
trustworthy.

So the decision separates *production* from *acceptance*. Every
parallel or delegated draft is written to a quarantine location —
`docs/review-pending/`, each draft headed `DRAFT — NOT ACCEPTED —
review-pending` — and never directly into the canonical tree of ADRs,
spec, or code. Quarantine is not a staging convenience; it is the
Chesterton's fence made physical. A draft outside it has no fence.

Nothing graduates — to an ADR, a spec, code, or a commit — without an
explicit **consolidated review** in which the principal directs, item by
item, what is accepted. Acceptance is an action the principal takes, not
a state a draft drifts into.

Parallel writers are made safe structurally, not by hope. Before fan-out
the coordinator pre-assigns numbering, cross-references, and file
ownership; each agent owns exactly one non-overlapping file. Concurrent
writes therefore cannot collide, and the returned set is internally
consistent before review begins. Coordination is paid up front, once, by
one actor — not discovered as conflict after the fact.

## Knife-edge

The quarantine directory *is* the fence and the consolidated review
meeting is where ADR-0002 and ADR-0003 are actually enforced — that
review is the only place delegated framing is examined as the drafter's
contribution and the only place work is checked against verified-work
discipline before it becomes load-bearing. Skip the meeting and both
collapse: unreviewed framing and unverified claims pass straight into the
canonical tree wearing the authority of the tree. The temptation is
always speed — the review feels like the slow step, so the pressure is
to wave drafts through. The gate erodes precisely at the moment it is
most load-bearing. Holding the knife-edge means the review is
non-optional even when fan-out has already produced clean-looking output.

## Alternatives rejected

**Parallel agents writing directly into the canonical tree.** Two
failures at once: concurrent writers race on shared files and lose work,
and unreviewed content becomes load-bearing the instant it lands. The
tree's authority gets lent to text no one accepted.

**Auto-merging agent output.** A merge is a structural decision made by a
mechanism instead of the principal. It resolves conflicts syntactically
while silently accepting the content — exactly the acceptance-by-drift
this ADR exists to forbid.

**An implicit "looks fine, ship it" acceptance with no explicit review
gate.** "Looks fine" is not a decision; it is the absence of one.
Without a named gate ADR-0002 and ADR-0003 have no point of enforcement,
and the discipline they record degrades to advice.

**Fanning out without pre-assigned file ownership.** Overlapping writers
collide, cross-references drift out of sync, and edits silently overwrite
one another. The parallelism that was supposed to save time produces a
set that must be reconciled by hand — often slower than serial, and
lossy.

## Consequences

This is how throughput scales without losing the Chesterton's fence:
production parallelizes, acceptance stays singular and explicit. The cost
is a real, non-skippable review step and up-front coordination by the
coordinator before any agent is dispatched.

This ADR presupposes ADR-0002 and ADR-0003. They supply *what* the
consolidated review checks; this ADR supplies *where* that check is
forced to happen. Remove either and the quarantine still holds the line
but the review has nothing to enforce; remove this ADR and they have no
guaranteed venue. The three are load-bearing together.
