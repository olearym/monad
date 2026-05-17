# 0003 — Verified-work discipline: gate on machine-checkable outcomes; never assert unverified work

> "The first principle is that you must not fool yourself—and you
> are the easiest person to fool."
> — Richard Feynman, "Cargo Cult Science," Caltech (1974)

Status: **Accepted** — instance of ADR-0001; the integrity floor ADR-0002 and ADR-0004 stand on.

A completion or verification claim gates **only** on machine-checkable
signals: a process exit code, real test output, an actual tool result.
It never gates on a grep, on eyeballing a diff, on an asserted label,
or on the intent behind the work. The words "verified", "done",
"passing" — and any result-bearing content — may be written only when
a check actually produced them. If no check produced the result, the
result is not written.

When verification is delegated, it is relayed honestly: its limits and
what it does **not** cover travel with it. An unknown is reported as
unknown — plainly, in those words — never inferred into success
because the rest looked fine.

This discipline is recorded because a real fabrication incident
occurred: work was narrated as verified that no check had produced.
The rule is the fence against its recurrence. That is the why a cold
contributor needs and would not otherwise have; without it the rule
reads as ceremony and gets relaxed under deadline.

## Knife-edge

Instrument and verify the **act and its outcome**, not the
instruction that requested it nor the label that asserts it. "The
instruction said to" is not evidence the act happened; "marked
passing" is not evidence anything passed. The failure mode is silent:
a fabricated result carries no error, emits no warning, and reads
exactly like a true one. Only the machine-checkable signal
distinguishes them, so only the machine-checkable signal counts.

## Alternatives rejected

- **Trust the narrative** — accept an assertion of success in place
  of the gate. Rejected: this is precisely the failure that occurred.
  A confident sentence is indistinguishable from a true one until a
  check disagrees; removing the check removes the only thing that
  could.
- **Grep or visual scan as proof-of-correctness** — treat "I looked
  and it seemed right" as verification. Rejected: a scan confirms the
  presence of a string, not the correctness of behavior; it cannot
  observe what it did not think to look for, and its silence is read
  as a pass.
- **Smooth a delegated check's caveats** — present a clean result by
  dropping the "but only under X" the delegate attached. Rejected:
  the caveat is the verification's actual scope; deleting it
  manufactures coverage that was never run.
- **"The instruction said to" as evidence** — count the existence of
  a directive as proof its act was performed. Rejected: instructions
  describe intent, not outcome; the gap between them is exactly where
  fabrication lives.

## Consequences

This is the integrity floor. ADR-0002's honest attribution is theatre
if the work being attributed was never verified; ADR-0004's
consolidated review is theatre if the drafts under review carry
asserted rather than checked results. Both presuppose this floor. The
cost is borne up front — claims wait on real signals and slow work
slows visibly — and that visible slowness is the intended trade: an
honest "unknown" is cheaper than a silent false "done", which is
discovered late and trusted until then.
