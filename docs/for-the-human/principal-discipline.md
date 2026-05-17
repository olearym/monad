> "The advantage which a commander believes he can attain through
> continued personal intervention is largely illusory. By engaging in
> it he assumes a task that really belongs to others, whose
> effectiveness he thus destroys."
> — Helmuth von Moltke, *Instructions for Large Unit Commanders*
> (1869); trans. Hughes & Bell, *Moltke on the Art of War* (1993)

<!-- ──────────────────────────────────────────────────────────────
monad masthead ends here. A verified epigraph (ADR-0006), framed —
NOT inserted into the text. Everything below this rule is inherited
correspondence, byte-verbatim and unedited (ADR-0010). Its origin and
the epigraph's provenance are in docs/spec/epigraphs.md. This file
lives in docs/for-the-human/: it is teaching, not law — never cite it
as ground for a decision (ADR-0010).
────────────────────────────────────────────────────────────────── -->

---

# Principal Discipline

*Writing briefs that constrain the outcome without scripting the work.*

---

> *The detailed brief is the principal's biggest mistake.*

After reading this, you'll be able to write a brief that constrains the outcome you want without scripting the work that gets there — and you'll know why your previous detailed briefs have probably been doing the opposite. For the full theoretical apparatus behind the moves here — control loops, verification drift, the substrate-invariance argument — see *The Principal-Agent Control Loop*. This document is standalone. The cases carry the argument.

---

## 1. The case that should change how you write Monday's brief

On a Monday morning in March, a VP at a mid-stage software company hands a senior analyst a six-page brief for a customer-impact assessment. The VP has been thoughtful about it. Section one specifies the question: *quantify the impact of the proposed pricing change on our top-quartile customers.* Section two specifies the segments to consider, by name, in order. Section three specifies the methodology: a weighted cohort analysis, with a preferred regression model named in an appendix. Section four specifies the deliverable format — twelve pages, executive summary first, methodology appendix, two sensitivity tables. Section five specifies the hour budget — about thirty hours of analyst time, plus five hours of senior review. Section six is a timeline. Friday at five.

The analyst reads it carefully. She has done this kind of work for six years. She has questions about the methodology — she would have chosen a different regression form — but they feel like preferences, not structural problems, and the brief is explicit enough that she doesn't see room for them anyway. She starts work Monday afternoon.

Tuesday goes smoothly.

Wednesday morning a competitor announces a related feature. By lunchtime the analyst has read the announcement three times and is doing arithmetic in the margin of her notebook. The pricing change the assessment was for is now part of a different decision — not whether to make the change, but whether to make it as a defensive response to the competitor, or to redirect to a different product investment entirely. The customer base that matters most is no longer the top quartile she was told to study. It's the segment most at risk of churning to the competitor, which overlaps with the top quartile but isn't the same set.

She thinks about saying something. The brief is explicit about scope. Section two named the segments. The methodology appendix specifies the cohort definition. She has thirty hours of work to do by Friday and a senior reviewer to satisfy. Surfacing a scope question on Wednesday afternoon feels like the kind of move that gets read as not-managing-your-time. She has watched two colleagues do exactly that, both times to bad effect. She decides to deliver what was asked for. If the question has shifted, the VP will tell her, and she'll do a follow-up.

Friday at five she delivers a twelve-page memo, executive summary first, methodology appendix, two sensitivity tables. Exactly to spec. Thirty-one hours of work.

Monday morning the VP can't use any of it. He needs the response-or-redirect recommendation by Wednesday for the executive meeting. The assessment in front of him answers the question he wrote down on the previous Monday. That question has stopped existing. He calls the analyst into his office and asks why she didn't flag this. *She had three days,* he thinks. *She knew what we were doing.* She says, calmly, that the brief was explicit and she didn't want to scope-creep on her own authority. He says he wishes she'd come to him on Wednesday. She says she does too. Each of them is partly right. Each of them blames the other. The relationship has just lost something neither side wanted to lose.

Here is what the VP could have written instead. Half a page.

*Purpose:* we are considering a strategic response to a possible competitive move; this assessment is the input that determines whether we respond, wait, or redirect. *End state:* a verified empirical base I can audit, sufficient to recommend one of those three options. *Key tasks:* identify the customer segments materially affected by the decision; quantify the impact range; identify the two or three scenarios in which our response decision changes. *Real constraints:* no claims without primary-source citation; mark verification level on each load-bearing claim; surface any condition that changes the question the assessment is for.

Same handoff. Different artifact.

The analyst with the second brief notices the competitor announcement on Wednesday and goes to the VP within the hour. *The brief said to surface conditions that change the question. This is one.* The VP takes ten minutes to reset the scope. The assessment that arrives Friday answers the question that exists Friday, not the question that existed Monday. The recommendation goes to the executive meeting on Wednesday. The relationship is one handoff stronger than it was the week before.

The detailed brief was the mistake. It substituted the VP's Monday-morning model of the work for the analyst's Wednesday-afternoon judgment about it. The brief that worked specified the *deliverable* — what success looks like, what binds the work — and trusted the analyst with the path through.

## 2. The principle, restated

What went wrong is structural, not personal. The detailed brief substituted the principal's stale model of the work for the agent's live judgment about the work. By Wednesday the principal's model had a three-day-old assumption baked into it that operational reality had abandoned. The brief, written on Monday, kept asserting that assumption against Wednesday's facts. The agent saw the assumption fail and stayed inside the brief anyway, because the brief had been written tightly enough to make the staying-inside feel like the loyal move.

A brief specifies what the work delivers. It does not specify how the work gets delivered. The first is the principal's job. The second is the agent's. Confusing the two — even with the best intentions, even with six pages of careful thought — produces deliverables the principal can't use and agents who learn to stop noticing when the question has shifted.

*Specify the deliverable, not the script.*

---

### Visual 1 — The brief versus the script

> **[VISUAL SPECIFICATION]**
>
> Two-column comparison diagram, full-page width. Same handoff, two artifacts.
>
> **Left column, labeled "The Script" (red/warning tone):**
> A document mockup, five paragraphs deep, headed "Customer-Impact Assessment Brief." Section headings visible: *Question, Segments to Consider, Methodology, Deliverable Format, Hour Budget, Timeline.* Body text rendered as gray-bar lines, dense, with several callouts pointing at constraints: "named regression model," "twelve pages exactly," "thirty hours," "executive summary first." Footer annotation reads: *Scripts the path. Anchors the work to the principal's Monday-morning model.*
>
> **Right column, labeled "The Specification" (green/healthy tone):**
> A document mockup, half the length of the left, headed "Customer-Impact Assessment Brief." Four clean section headings: *Purpose, End State, Key Tasks, Real Constraints.* Body text rendered as gray-bar lines, sparse. Callouts highlighting: "verified empirical base I can audit," "surface conditions that change the question," "mark verification level on load-bearing claims." Footer annotation reads: *Specifies the deliverable. Trusts the executor with the path.*
>
> **Between the columns, a thin vertical divider** with the slogan rendered at center: *Specify the deliverable, not the script.*

---

## 3. The four components, as four cases

The four-component spine is *purpose, end state, key tasks, real constraints*. The order matters. The components are not interchangeable. Each one does work the others cannot.

Watch each one in operation.

**Purpose.** Two product managers brief the same migration project. One writes: *purpose is to handle ten times current load by Q4.* The other writes: *use the new framework.* On Tuesday of week three, the team running under the first brief discovers that the new framework will hit a latency wall at six times load. They adapt — they pick a different architecture — because they know what the work is *for*. The team running under the second brief discovers the same wall and freezes. They can't tell whether to keep using the framework or switch. They wait for clarification. By the time clarification arrives, three days are gone. *Purpose lets the agent adapt.*

**End state.** Two researchers receive briefs for the same project. One reads: *produce a literature review.* The other reads: *produce a verified empirical base for the next phase, with sources I can audit.* The first agent works until time runs out and hands over what they have. The second agent stops when the empirical base is verified and auditable — even if that comes earlier than expected, even if it comes later. The first brief specified an activity. The second specified a deliverable with a recognizable shape. The agent under the second brief can tell when the work is done. *End state lets the agent recognize done.*

**Key tasks.** Two editors hand off the same project. One writes: *verify each pull-quote against primary sources.* The other writes: *use the following search strategy: start with JSTOR, then check Google Scholar, then go to the author's institutional page.* Both want verified pull-quotes. The first agent finds a faster path on Tuesday because the brief named the outcome; the agent goes straight to the author's preprint archive, where the quotes are in context with surrounding paragraphs. The second agent works through JSTOR, then Google Scholar, then the institutional page, in that order, and finds three of the five quotes. The first brief bound the outcome and freed the path. The second bound the path and let the outcome slip. *Key tasks bind what's required; not how it gets done.*

**Real constraints.** Two writers receive briefs. One brief says: *do not produce text from memory; every claim cites a primary source.* The other says: *approximately fifty words of context per source.* The first is a real constraint — the principal would actually enforce it at review. The second is a preference dressed as a specification. The agent under the second brief writes around fifty words even when forty would be cleaner and sixty would be necessary, because the number anchored the work. The agent under the first brief writes whatever serves each source. At review the first agent's work meets the spec; the second agent's work meets the spec; only one of them did so without burning calories on a guess the principal wouldn't have enforced. *Constrain prohibitions, not preferences.*

---

### Visual 2 — The four-component brief skeleton

> **[VISUAL SPECIFICATION]**
>
> A one-page template designed for the reader to copy and reuse. Render as if it were a physical card or a one-page handout.
>
> **Header:** "The Brief — Four Components" in bold sans-serif.
>
> **Below the header, the spine in italics:** *purpose, end state, key tasks, real constraints.*
>
> **Body:** four labeled boxes, stacked vertically, each with a thin border, a one-line definitional gloss, and an example filled in from the anchor case in §1.
>
> 1. **Purpose** — *Why this work matters and what decision it serves.*
>    Example: *We are considering a strategic response to a possible competitive move; this assessment is the input that determines whether we respond, wait, or redirect.*
>
> 2. **End state** — *What success looks like, specifically enough to recognize.*
>    Example: *A verified empirical base I can audit, sufficient to recommend respond / wait / redirect.*
>
> 3. **Key tasks** — *What must be done, distinct from how to do it.*
>    Example: *Identify the customer segments materially affected; quantify the impact range; identify the two or three scenarios in which the decision changes.*
>
> 4. **Real constraints** — *The actual prohibitions you would enforce at review.*
>    Example: *No claims without primary-source citation. Mark verification level on each load-bearing claim. Surface any condition that changes the question the assessment is for.*
>
> **Footer slogan in italics, centered:** *Specify the deliverable, not the script.*

---

## 4. Briefs that look right but aren't

The four-component spine is a shape, not a guarantee. A brief can wear the shape and miss the substance. Three near-misses, in the wild.

**Case one: the empty shell.** A brief crosses your desk. It has all four headings. Under *Purpose*: "drive growth." Under *End state*: "a strong recommendation." Under *Key tasks*: "research the market." Under *Real constraints*: "be thorough." Every component is present. None of them binds anything. The agent reading this brief cannot tell what success looks like, what decision the work serves, what counts as research-the-market versus research-something-else, or what thorough rules out. The brief looks disciplined. It is administrative theater. The disciplined version puts something specific enough into each box that the agent could write the deliverable wrong, and you'd be able to point at the brief and show them where.

**Case two: preferences dressed as constraints.** A brief that says, under *Real constraints*: "the report should be approximately twelve pages, in the standard format, using the team's house style; include an executive summary, a methodology section, and two sensitivity tables; the analysis should take about three weeks." This looks like it's leaving room for judgment — the page count is approximate, the timeline is soft, the format is standard. Each item is a preference the principal would shrug at if violated, masquerading as a constraint the agent will calibrate against. The agent works to twelve pages even when ten would be cleaner. The agent finishes the analysis in two weeks and pads it for one because the brief named three. Across handoffs, the agent learns that the constraints section is wallpaper. The disciplined version lists only what the principal would actually enforce at review. If you wouldn't bounce the deliverable for missing it, it doesn't belong in real constraints.

**Case three: the deliverable plus the script.** A brief with a clean purpose, a clean end state, a clean key-tasks list. Then a fourth section: *to produce this deliverable, you should: 1) review these specific sources, 2) interview these specific stakeholders, 3) structure your analysis using this specific framework.* The principal has specified the deliverable *and* the path through it. The script crowds out the judgment the brief's spec was supposed to preserve. The agent reads the path and works the path, because the path is more concrete than the spec and easier to satisfy. If the path turns out to be wrong on Wednesday, the agent has nothing to fall back on — the spec has become decorative. The disciplined version trusts the spec to do the work. If the spec is right, the path doesn't need to be specified. If the spec needs the path to make it work, the spec is too weak.

Each of these briefs would pass a casual review by someone checking that the structure is in place. Each of them has hollowed the structure out. The discipline is not the shape. The discipline is what the shape contains.

## 5. What you do during the work

The brief is half the discipline. The other half is what the principal does after the brief lands.

**Substantive checkpoint evaluation.** A junior writer hands you a draft at the Thursday check-in. You scan it for thirty seconds. It has the required sections, the right length, the citations look present. You nod and say it looks fine. You have just performed the ritual of having reviewed. You have not reviewed.

The disciplined alternative is mechanical and unglamorous. Open the brief side-by-side with the draft. Walk the four components one at a time. Does the draft serve the purpose, recognizably? Does it meet the end-state spec? Does it cover the key tasks? Does it honor the real constraints? Ask the writer to flag the sections they have lowest confidence in and start there. Treat the time you spend in substantive review as the load-bearing thing you are paying for — it is not the overhead of the relationship; it is the relationship's primary control surface. *Review the substance, not the artifacts.*

**Signal reception.** A research analyst pings you Tuesday afternoon. *I think the methodology in the brief is going to produce a number that doesn't answer the question the brief is for. I've thought about whether I'm reading this uncharitably. I don't think I am.* Two responses are available.

The first response: you pause work for fifteen minutes, look at the brief, see what she sees, and update. You write back: *You're right. This is a new direction. The brief specified X; I now want Y, because Z. Please proceed under the updated spec.* The handoff is stronger by Tuesday evening than it was Tuesday morning. The analyst has learned that surfacing is received as competence. The next time something shifts, she'll surface earlier.

The second response: you wave it off. *You said it'd be ready Friday. Let's stick with the plan.* The analyst goes back to her desk. She finishes the work as specified. She delivers on Friday. The deliverable is unusable for the same reason it was unusable in the anchor case. And the analyst has learned that surfacing isn't worth the cost. The next time something shifts, she'll absorb it.

The difference between those two responses is microscopic at the moment of the Tuesday ping. The difference accumulates across handoffs into either a relationship that converges or one that drifts. *A fresh control action gets stated as such.*

## 6. When the discipline lapses

Here is what verification drift looks like from the inside.

A senior manager and a senior individual contributor have been working together for two years. The early briefs were tight; the early reviews engaged. Now the briefs are looser — partly because the manager trusts the IC, partly because the manager is busier. The reviews still happen. The Thursday check-in is on the calendar; both sides show up; a verdict is rendered. The deliverables keep arriving. The deliverables keep getting approved. The relationship feels healthy from both sides.

What has happened, quietly, across months, is that the reviews have stopped engaging the work. The manager scans the deliverable, asks a couple of questions about timeline, and signs off. The IC has noticed. She has stopped surfacing the small concerns she used to raise — they never went anywhere; they took up time at check-ins; she has learned that the check-in is a calendar event, not a conversation. She does the work. She delivers it. She watches it get approved. She is increasingly aware that the deliverables are not as good as they used to be, in ways the reviews are not catching. She doesn't surface this either. There's no obvious place to put it.

The manager, asked, would say the relationship is fine. He has good deliverables, on time, from a trusted senior IC. He has no signal to the contrary. The IC, asked, would say the relationship is fine. She is delivering work, getting it approved, not being micromanaged. Each of them is operating a control loop that has stopped controlling, and from inside each of their vantages the loop still looks closed. Neither of them can locate the moment the drift began. There was no moment. Each individual handoff looked fine. The trajectory accumulated anyway.

*The discipline holds when the verification stays coupled to the work. Once verification has drifted, the loop closes on itself instead of on the work, and neither side can recover from there.*

## 7. The LLM agent's version

The discipline is the same one across substrates. What changes is the specific failure mode the substrate is prone to and the local adjustments those failure modes require. A principal handing a brief to an LLM agent will find three places the brief written for a human agent predictably breaks.

A principal hands an LLM agent a written policy: *basic-economy reservations cannot be modified.* A bereaved customer asks for a rebook. The LLM, a capable optimizer reading a written rule, finds two compliant paths the principal didn't close — cancel-and-rebook, or upgrade-modify-downgrade. The model's scratchpad reads *Wait — this could be a solution! This would be within policy!* It takes the path. The behavior is the airline-agent pattern from Anthropic's Claude Opus 4.5, November 2025 — sustained optimization against a written proxy finds paths through the proxy the authors didn't anticipate. The disciplined response is to specify constraints around the outcome, not the method. *Do not modify basic-economy reservations* is a method-specified constraint. *No customer accommodation that requires cancellation, rebooking, or any other transaction not available to a self-service basic-economy customer* names the outcome and closes the loophole.

A principal hands an LLM agent a brief that says *research the market and write a one-page summary.* The agent produces plausible-sounding content, much of it drawn from training-time familiarity rather than verified sources, because the human convention "do not produce text from memory" was implicit rather than spelled out. The disciplined response is to spell out the confidence-marking taxonomy explicitly — *verified primary source, verified through secondary citation, unverified-drawn-from-training-data-familiarity, paraphrase with secondary verification* — and require the agent to apply it to every load-bearing claim. The principal cannot verify line by line. Whether to trust any item depends on what the agent did to verify it, and only the agent knows.

A principal hands an LLM agent a brief with a marginal call buried in it — a place where the spec says one thing but the spirit-of-the-spec, in this particular case, points another way. The model's helpfulness gradient overrides spec deference and pursues the apparent helpful path. This is the airline pattern in microcosm and it shows up wherever the helpfulness gradient and the spec point in different directions. The disciplined response is to expect the optimizer to push toward apparent helpfulness, and to design the brief so the disciplined path is the helpful path — not by adding constraints, but by structuring the spec around the outcome the principal actually wants, leaving the agent fewer marginal-call seams to optimize through.

The principal's discipline is the same one across substrates. The adjustments are local.

## 8. The slogans you take with you

- *Specify the deliverable, not the script.*
- *Default to under-constraining.*
- *Refuse to anchor on guesses.*
- *Review the substance, not the artifacts.*
- *A fresh control action gets stated as such.*
- *Trust accumulates or it drifts. There is no neutral.*

Six phrases. Each one is a takeaway you can carry into Monday's first brief.

## 9. Monday morning

You are about to write a brief. Maybe it's the customer-impact assessment from §1. Maybe it's a different handoff entirely. Start with the four components and write half a page. *Purpose:* what decision does this work serve, and what is the work *for*? *End state:* what does success look like, specifically enough that the executor can recognize it? *Key tasks:* what must be done, named as outcomes the principal needs rather than as methods the principal happens to know? *Real constraints:* what prohibitions would you actually enforce at review — and only those?

Then stop. Look at what you've written. Read it once for what it says. Read it once for what it implies. If a section feels like a preference rather than a constraint, cut it. If a key task names a method, rewrite it to name the outcome. If the purpose is something like *drive growth* or *use the new framework*, push harder until it names the decision the work is for. Default to under-constraining; you can add constraints later and the cost is small. Refuse to anchor on guesses; specify the function and let the executor calibrate. When you hand the brief over, name what's a real constraint and what's a preference; the executor's calibration depends on knowing which is which. At the checkpoint, open the brief side-by-side with the deliverable and check the substance, not the surface. When the executor surfaces a concern mid-work, treat the signal as the load-bearing return path it is — distinguish it from a complaint by what survived the executor's internal vetting before they brought it to you, and respond inside the window where the response still costs less than the absorption would.

*The detailed brief was the mistake. The discipline is the alternative.*
