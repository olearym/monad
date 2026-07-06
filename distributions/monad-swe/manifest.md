# monad-swe

Status: accepted.

Inherits: Monad v2.

Domain:
Software design, implementation, review, testing, and release.

Users:
Human maintainers working with coding agents.

Purpose:
Keep agent-assisted software work traceable from task to change to
evidence to human acceptance.

Core unchanged:
Agent output is draft until accepted. Passing tests may be required
evidence, but tests do not accept the work.

Adds:

- PR evidence contract.
- Test, lint, typecheck, and manual-verification gates.
- Migration and rollback register.
- Known-open or not-fixed ledger.
- Architecture decision prompts for durable design changes.

Evidence rules:

- Report exact checks run, outcomes, and scope.
- Separate built, mechanically checked, exercised, reviewed, and
  accepted.
- Keep unrun tests, unexercised paths, and known risks visible.

Review gates:

- Code review before merge.
- Migration or rollback review for risky changes.
- Release-readiness review before public release.

Not for:

- Product strategy, general writing, private project lore, or research
  claim governance.
