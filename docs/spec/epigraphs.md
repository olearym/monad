# Spec — epigraph provenance

Fence-sign: docs/decisions/0007-epigraph-provenance-in-spec-layer.md
(why this ledger exists and where it lives) and
docs/decisions/0006-verified-human-quote-epigraph.md (the epigraph
practice it serves).

Current-state register: which epigraph each artifact bears and how it
was verified. Facts only — no rationale for the choice (that is
ADR-0006 and the decision record). Rewritten in the same change that
alters an epigraph (ADR-0005).

Verification key: **self-verified** = independently re-confirmed
against a primary or primary-faithful source during selection;
**agent-verified** = confirmed with cited provenance by a research
agent, not independently re-checked.

| Artifact | Epigraph (opening) | Source | Verification | Honest flags |
|---|---|---|---|---|
| `README.md` | "Every piece of knowledge must have a single, unambiguous, authoritative representation…" | Andrew Hunt & David Thomas, *The Pragmatic Programmer* (1999), p. 328 | agent-verified | — |
| `CLAUDE.md` | "A map is not the territory it represents, but, if correct…" | Alfred Korzybski, *Science and Sanity* (1933), p. 58 | agent-verified | full form used; popular short "the map is not the territory" is NON-verbatim |
| `docs/decisions/README.md` | "A new person coming on to a project may be perplexed… […] afraid to change anything…" | Michael Nygard, "Documenting Architecture Decisions" (2011) | self-verified | two non-contiguous verbatim fragments joined by `[…]`; continuous sequencing NOT verified; lowercase "the" preserved (mid-sentence fragment) |
| `docs/spec/README.md` | "Now, here, you see, it takes all the running you can do, to keep in the *same* place." | Lewis Carroll, *Through the Looking-Glass* (1871), ch. II | agent-verified (Project Gutenberg) | original italicises "same"; popular conflated "run twice as fast" tail deliberately NOT appended |
| `memory/MEMORY.md` | "Those who cannot remember the past are condemned to repeat it." | George Santayana, *The Life of Reason* (1905), p. 284 | self-verified | this exact form is the genuine original; Burke/Churchill attributions are the misquotes |
| ADR-0001 | "…a fence or gate erected across a road… 'If you don't see the use of it, I certainly won't let you clear it away…'" | G. K. Chesterton, *The Thing* (1929), "The Drift from Domesticity" | agent-verified (American Chesterton Society) | tightened with explicit ellipses; verbatim words only, no smoothing across cuts |
| ADR-0002 | "A beginning is the time for taking the most delicate care that the balances are correct." | *from "Manual of Muad'Dib" by the Princess Irulan* (Frank Herbert, *Dune*, 1965) | self-verified | in-world attribution reproduced exactly + real-world citation; first sentence of the source epigraph only |
| ADR-0003 | "The first principle is that you must not fool yourself—and you are the easiest person to fool." | Richard Feynman, "Cargo Cult Science," Caltech (1974) | self-verified (Caltech library archive) | em-dash per source |
| ADR-0004 | "Looked at from one side, the wall enclosed a barren sixty-acre field… in quarantine." | Ursula K. Le Guin, *The Dispossessed* (1974), ch. 1 | agent-verified | tightened with explicit ellipses; one middle clause elided & flagged; verbatim words only |
| ADR-0005 | "A lie which is half a truth is ever the blackest of lies." | Alfred, Lord Tennyson, "The Grandmother" (1864), st. VIII | agent-verified | genuine Tennyson (commonly mis-assumed apocryphal) |
| ADR-0006 | "Every civilization must contend with an unconscious force which can block, betray or countermand…" | *Tleilaxu Theorem (unproven)*, Frank Herbert, *Dune Messiah* (1969), ch. 3 epigraph | self-verified | chapter-level locator only (print page/edition NOT pinned); in-world "Tleilaxu Theorem (unproven)" reproduced exactly; principal's recalled gloss corrected at source (Theorem not "law"; "unconscious" not "invisible"; "civilization/collectivity" not "societies") |
| ADR-0007 | "What can be asserted without evidence can also be dismissed without evidence." | Christopher Hitchens, "Mommie Dearest," *Slate* (2003); restated *God Is Not Great* (2007) | self-verified | original 2003 wording includes "also" (popular form drops it — original used); modernises Latin *"Quod gratis asseritur, gratis negatur"* — Hitchens popularised, did not invent |
| ADR-0008 | "What from your fathers' heritage is lent, / Earn it anew, to really possess it!" | J. W. von Goethe, *Faust* I (1808), ll. 682–683, trans. Bayard Taylor (Project Gutenberg #14591) | self-verified | English is translator-dependent — Bayard Taylor's rendering used; German original verbatim: *"Was du ererbt von deinen Vätern hast, / Erwirb es, um es zu besitzen."* |
| ADR-0009 | "The limits of my language mean the limits of my world." | Ludwig Wittgenstein, *Tractatus Logico-Philosophicus* §5.6 (1922), trans. C. K. Ogden | self-verified | translator-dependent — Ogden (made with Wittgenstein's cooperation) pinned; Pears/McGuinness rendering near-identical |
| ADR-0010 | "I am glad to learn in order that I may teach." | Seneca, *Epistulae Morales* VI, trans. R. M. Gummere (Loeb) | self-verified | independently confirmed against Wikisource Gummere text, Letter 6, context contiguous |
| `docs/for-the-human/README.md` | "Read not to contradict and confute; nor to believe and take for granted; nor to find talk and discourse; but to weigh and consider." | Francis Bacon, "Of Studies" (1625) | self-verified | independently confirmed across multiple full-text sources; modern-spelling form (1625 orthography differs — a spelling variant, not an attribution issue); truncated misquote rejected |
| `docs/for-the-human/agent-discipline.md` | "…to say what the legislator himself would have said had he been present, and would have put into his law if he had known." | Aristotle, *Nicomachean Ethics* V.10 (Bekker 1137b), trans. W. D. Ross (1908) | self-verified | **monad masthead frame over inherited verbatim correspondence (ADR-0010)** — not the inherited author's line; Ross translation pinned (Rackham/Loeb differs — do not blend); leading ellipsis = tail of the V.10 equity sentence; originating corpus not named (ADR-0009) |
| `docs/for-the-human/principal-discipline.md` | "The advantage which a commander believes he can attain through continued personal intervention is largely illusory. By engaging in it he assumes a task that really belongs to others, whose effectiveness he thus destroys." | Helmuth von Moltke, *Instructions for Large Unit Commanders* (1869); trans. Hughes & Bell, *Moltke on the Art of War* (1993) | agent-attested, multi-source (tier A, principal-accepted) | **monad masthead frame over inherited verbatim correspondence (ADR-0010)** — not the inherited author's line; attested via multiple independent scholarly citations of the Hughes/Bell 1993 translation, **exact page NOT independently scan-confirmed** (principal-accepted at this tier per ADR-0007; resolve to self-verified if ever page-confirmed); originating corpus not named (ADR-0009) |
| ADR-0011 | "At the bottom of the heart of every human being… It is this above all that is sacred in every human being." *(full passage in the ADR)* | Simone Weil, "Human Personality" / *La Personne et le sacré* (1943), trans. Richard Rees | self-verified | full passage independently confirmed verbatim against the complete essay text; Rees translation appears in *Selected Essays 1934–43* (OUP 1962) and *Simone Weil: An Anthology* (Penguin 2005) — same translation, an edition nuance, not an attribution issue |

Recorded alternate, not in use: ADR-0006 — Michael Polanyi, *The
Tacit Dimension* (1966), p. 4: "We can know more than we can tell."
(also recorded in the ADR-0006 body).
