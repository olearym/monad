# tools

`rot_check.py` — a domain-agnostic doc/data consistency check. It runs
deterministic checks over the repo it sits in (ADR ↔ index agreement,
zero-padded unique numbering, Status lines, quarantine draft headers,
numbering gaps).

Run from the repo root: `python3 tools/rot_check.py` (stdlib only, no
arguments). It is **on-demand** — a gate companion invoked per the
change loop, not a background job.

Findings report in three buckets, and the bare word "clean" is never
printed (success reads `deterministic=OK`):

- **DETERMINISTIC** — machine-decidable. Any finding here fails the
  gate (non-zero exit).
- **KNOWN-OPEN** — explicitly parked/acknowledged (e.g. a Superseded
  entry). Listed, never an error.
- **HUMAN-JUDGEMENT** — surfaced but not machine-decidable; a person
  must reconcile. Never auto-passed, never fails the gate.

See `docs/decisions/README.md` for the documentation & decision model.
