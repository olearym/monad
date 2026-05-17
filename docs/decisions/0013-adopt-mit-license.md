# 0013 — Adopt the MIT License for the monad repository

> "Legum ministri magistratus, legum interpretes iudices, legum denique idcirco omnes servi sumus ut liberi esse possimus."
> "The magistrates are the agents of the law, the judges its interpreters and, on that account, we are all servants of the law in order that we may be free."
> — Cicero, *Pro Cluentio* (66 BC), §146; trans. H. Grose Hodge (Loeb Classical Library, 1927)

Status: **Accepted** — instance of ADR-0001; interacts with ADR-0008
(adoption model); the `LICENSE` file is the governed artifact, its
fence-sign pointer carried in the README (not inline — see below).

monad ships *frozen decisions* meant to be copied and made one's own
(ADR-0008: adopt by template/copy, never fork; outgrow only by a
superseding ADR). Until now the repository asserted no license, which
under default copyright law means *no permission to use it at all* —
the exact opposite of its purpose. This ADR grants that permission.

**Decision: the MIT License.** A universally recognized SPDX license,
machine-detectable by GitHub/SPDX/scanners, carrying an explicit
warranty-and-liability disclaimer, at near-zero ceremony — the right
weight for a work that is mostly governed prose plus one small
stdlib script, and that exists to be taken and owned.

The structural why is the rejected-alternatives analysis below: among
*permissive* options the substantive case narrows to MIT vs CC0 vs
Apache-2.0, and each of the others carries a cost MIT does not. The
selection *among the surviving permissive options* was the principal's,
made on resonance (the 13 ↔ MIT correspondence) — recorded here as a
resonance selection, not retrofitted into a fabricated technical
tiebreak (ADR-0003: assert only what is true; do not rationalize).

## Knife-edge

The `LICENSE` file must remain **byte-exact standard MIT text** or
license-detection silently fails — and mutating it to carry an inline
fence-sign pointer would be exactly the context-contamination the
layered model forbids (ADR-0001), at the one file that must stay
canonical. Therefore the fence-sign pointer to this ADR lives in the
README's `## License` line (the README points, never argues — its own
rule), and this ADR points outward at the `LICENSE` artifact. The
other edge: the MIT grant covers monad's **own authored content**; it
does **not** purport to relicense the third-party epigraphs quoted
throughout under short-quotation/fair-use, nor the byte-verbatim
inherited bodies in `docs/for-the-human/` whose provenance and framing
are governed by ADR-0010. This carve-out is stated, not silent.

## Alternatives rejected

- **CC0-1.0 (public-domain dedication).** The closest fit to the
  copy-and-own model, but it surrenders attribution entirely and rests
  on a weaker disclaimer than a recognized license's express warranty
  waiver. Rejected by principal decision in favour of a recognized
  SPDX license carrying an explicit disclaimer.
- **Apache-2.0.** Heaviest ceremony (NOTICE machinery, contributor
  terms); its express patent grant is near-moot for a governance
  template with negligible patentable surface. Rejected as
  over-weight for this artifact.
- **CC-BY-4.0.** A content license, apt for a prose-dominant work, but
  its attribution condition carries the same ADR-0008 friction as MIT
  with materially less repo-tooling recognition. Strictly dominated by
  MIT here.
- **GPL / MPL copyleft.** Rejected outright: reciprocity (share-alike)
  contradicts ADR-0008's adopt-and-diverge-by-deliberate-decision —
  monad *wants* downstream divergence and owes nothing back.
- **No license (status quo).** Rejected: default copyright grants no
  permission, defeating the template's entire purpose.

## ADR-0008 interaction (acknowledged, judged immaterial)

MIT's retain-the-notice condition rubs lightly against the
copy-and-`git init` adoption flow: an adopter either carries a stale
upstream notice or removes it. MIT expressly permits sublicensing, so
an adopter may relicense their derivative under their own terms; the
friction is a single file's notice line, judged immaterial against
MIT's recognition and disclaimer value. Recorded here rather than
hidden (ADR-0003).

## Consequences

- A `LICENSE` file is added at repo root: standard MIT text,
  `Copyright (c) 2026 Megan Rose O'Leary Huffman`, byte-exact, no
  inline pointer.
- The README gains a short `## License` section: a one-line statement
  plus the fence-sign pointer to this ADR (the README's only role
  here — pointing).
- This ADR is added to `docs/decisions/README.md` (index + live
  status) and to the root README's "The decisions" list; the
  inherited-range prose moves to 0001–0013.
- The epigraph's provenance — Latin self-verified, comma-before-*ut*
  edition-variable (no-comma form pinned), English pinned to Hodge
  (Loeb 1927) but Loeb primary page not scan-confirmed (tier-A,
  principal-accepted; resolve to self-verified if ever page-confirmed)
  — is recorded honestly in the ledger (ADR-0007), not narrated here.
- `rot_check`'s ADR↔index, README↔ADR, and ledger↔ADR bijections
  require the index line, README bullet/range, and ledger row to ship
  in the same commit as this ADR; they do.
