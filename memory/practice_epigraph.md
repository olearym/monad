# Practice — the verified human-quote epigraph

Fence-sign: docs/decisions/0006-verified-human-quote-epigraph.md —
that ADR holds the why; this file is the how.

## Placement & format (every README, CLAUDE.md, ADR)

- Exactly **one** epigraph per artifact. A Markdown blockquote
  **immediately under the H1 title**, then a blank line, then the
  rest. For an ADR the order is: title → epigraph → `Status:` → body.
- Last blockquote line is the attribution, em-dash led:
  `> — Author, *Work* (year), locator`.
- If the source attributes the line to an in-world/fictional source,
  reproduce that attribution **exactly as printed** *and* give the
  real-world citation separately, e.g.
  `> — *from "Manual of Muad'Dib" by the Princess Irulan* (Frank
  Herbert, *Dune*, 1965)`.

## Verbatim discipline (same bar as any claim — ADR-0003)

1. The quoted words are exact. Preserve the source's typography
   (italics, punctuation, the em-dash/spelling it actually uses).
2. Truncate only with a visible ellipsis. Non-contiguous verbatim
   fragments from one source are joined with a bracketed `[…]` that
   does **not** claim adjacency; never smooth across a cut; never
   reconstruct a passage whose sequencing you could not verify.
3. Cite the most precise locator you actually confirmed (page if
   pinned; otherwise chapter/section) and no finer. State the limit
   honestly rather than inventing precision.
4. Treat the famous-misattribution class as hostile (the popular
   wording is usually the wrong one). Verify against a primary or
   primary-faithful source before it ships.
5. **No verified quote is an acceptable, recorded state.** Leave the
   masthead blank rather than fill it with an unverified or
   "close enough" line. A blank is honest; a wrong masthead is the
   ADR-0003 failure at maximum visibility.

## Record the provenance (ADR-0007)

- Every epigraph's provenance is recorded in `docs/spec/epigraphs.md`
  — one row per artifact: quote, source, verification status, honest
  flags. Facts only, no rationale.
- Update that row in the **same change** that adds or alters an
  epigraph (ADR-0005 same-change discipline). The research scratch is
  quarantine (ADR-0004): distil it into the ledger, then discard it —
  never let provenance live in `review-pending/`.

## Selection (the mechanism is the rationale — ADR-0006)

- The apparatus only *supplies* verified candidates and surfaces them
  as drafts (ADR-0002/0004). It never seats one.
- The principal *recognizes* the line that carries the essence and
  accepts it on resonance; that recognition is not overruled by the
  apparatus, by fluency, or by how well a quote argues.
- Verify even a quote the principal recalls from memory — confirm or
  correct it at the source; do not reproduce a remembered gloss.

## Strip rule (the knife-edge — never citable as ground)

The epigraph indicates; it does not adjudicate. If any sentence
anywhere leans on it as a premise ("as the epigraph says, therefore…")
the contamination has already happened — strip that dependency. The
epigraph carries no load but resonance.
