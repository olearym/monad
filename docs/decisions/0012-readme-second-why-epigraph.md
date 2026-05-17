# 0012 — The README carries a second, "why", epigraph; ADR-0006's "exactly one" is amended for the README only

> "The art of progress is to preserve order amid change, and to
> preserve change amid order."
> — Alfred North Whitehead, *Science and the Modern World* (1925),
> ch. 2

Status: **Accepted** — instance of ADR-0001; **amends ADR-0006** —
supersedes its "exactly one epigraph" count *for the root README
only*; ADR-0006's body stays frozen/append-only, its fence unchanged
and re-applied here; the index carries the amended status.

ADR-0006 fixes exactly one verified epigraph per README, CLAUDE.md,
and ADR — the lowest-resolution, highest-fidelity kernel that
*indicates, never adjudicates*. The root README is monad's front
door. One structural-essence epigraph (the *what* — a single
authoritative home per fact) does not carry the *purpose the
structure serves* — the felt *why*. This ADR amends ADR-0006's count,
**for the root README only**: the README carries two epigraphs — a
structural one and a purposive ("why") one. Every other artifact
remains exactly one. The second epigraph is bound by ADR-0006's
fence, unchanged: verified to the same bar, *indicates-not-
adjudicates*, never citable as ground. It carries the **felt** why
(resonance); the **argued** why stays in the ADRs (ADR-0001; the
README's own "this README only points").

## Knife-edge

The second slot's hazard is that a "why epigraph" becomes the README
arguing its own rationale — ADR-0001 contamination, the README's
pointer-rule broken at the masthead. The fence is identical to
ADR-0006's and absolute: it indicates a felt centre; it never argues;
it is never citable as ground. The instant it reads as the README's
*justification* rather than its *resonance*, the amendment has failed
and it is the fifth-layer/contamination trap at the front door. Scope
is the other edge: **README only**. Generalising "a second epigraph"
to all artifacts is the rejected over-reach — it dilutes the kernel
ADR-0006's rationale depends on.

## Alternatives rejected

- **Edit ADR-0006 in place to read "one or two."** Rejected:
  ADR-0006 is append-only/frozen; amendment is a new ADR; the index
  carries live status (ADR-0001).
- **A second epigraph on every artifact.** Rejected: dilutes the
  lowest-resolution kernel (ADR-0006's own rationale); only the front
  door earns a second voice.
- **Put the "why" in README prose instead of an epigraph.** Rejected:
  that *is* the README arguing its why — ADR-0001 contamination / the
  README's pointer-rule. The epigraph form is exactly what lets the
  why be *present without being argued*.
- **Keep one; accept the front door under-carries its purpose.**
  Rejected by principal decision: the felt why is load-bearing for a
  front door, and ADR-0006's own theory permits it as resonance.

## Consequences

- The root README carries two epigraphs: structural (existing — Hunt
  & Thomas) and "why" (new — Knuth). Both fenced by ADR-0006
  (unchanged); both recorded in the ledger (ADR-0007) as two labelled
  `README.md` rows ("structural" / "why") so neither implies it
  covers both.
- ADR-0006's body is unchanged; its index line gets the append-only
  note "count amended for the README by ADR-0012."
- ADR-0012 itself carries exactly one epigraph (ADR-0006 unchanged
  for ADRs). Its provenance — including the corrected attribution
  (caught by the verified-work bar) and tier — is recorded honestly
  in the ledger, not narrated here (ADR-0007).
- `rot_check` unaffected in contract: its ledger↔ADR and README↔ADR
  checks are ADR-keyed; ADR-0006's one-per-doc was never gated, so
  the amendment breaks no check. (The 0012 bullet, range bump, and
  ledger row ship with this ADR because the existing gate requires
  them.)
- The pending README narrative-weave paragraph and the `CLAUDE.md`
  parallel-gap weave are sequenced *after* this ADR — it changes what
  the front matter is.
