---
name: de-ai-writing
description: "Detection-and-repair pass that removes the AI feel from Japanese drafts. Lists the draft's own tics first (structure declarations, negative parallelism, automatic triads, realizations inflated into universal laws, uniform sentence length, no author in the text), counts them, and cuts from the most frequent, rewriting only the narrative layer while keeping structure and measurements exact. Keeps claims on the author's side, defers evaluative judgments to the end of the sentence, and uses minimal punctuation. Scope: Japanese articles, with a first set of English tells recorded from a real review cycle. Use when an AI-drafted Japanese piece needs a de-AI pass at the local-md stage, before it enters an editor."
---

# Remove the AI Feel from a Draft (de-ai-writing)

## What this skill does and does not promise

- This skill is a detection-and-repair pass for AI-drafted prose in Japanese (scope decided 2026-12-04: Japanese articles first — the English tells are a different set; a first set of them, observed in a real review cycle, is recorded in the English section below as of 2026-12-05). It finds the patterns readers recognize as "AI-written" and removes them at the local-md stage, before the draft enters any editor.
- It cannot supply what makes a piece human: first-hand experience, real numbers, and a position worth stating. If those are missing, no amount of polishing fixes the piece. Say so instead of decorating it.
- "Make it sound human" is a banned instruction inside this skill. Vague humanizing requests produce a different template, not a human voice. Every fix below is a specific, countable edit.

## Three layers: common tics, Japanese-specific tics, the author's own preferences

- Layer 1, common: the Step 1 list items 1-9, 11, 12 and 15 — tics that mark AI prose for any author, drawn from published detection research and reader reports.
- Layer 2, Japanese-specific: Step 1 items 13 and 14, and the Japanese bullets in Step 2 (sentence chaining over chopping, judgments deferred to the end of the sentence, minimal punctuation as a translated-manual tell). These come from how Japanese prose itself works, not from one author. Item 10 is the English counterpart, kept for reference; this skill's scope is Japanese.
- Layer 3, the author's own: part of Step 2 is one author's layer — preferences taken from a single writer's corrections of his own drafts (the spoken register choices, not glossing terms his readers know, the two-part-frame ban). They are not universal laws. When reusing this skill for another author, keep layers 1 and 2 and replace layer 3 with that author's own observed preferences.

## Step 1: Make the draft list its own tics first

Before editing, list the draft's own offenders, in this order of suspicion. Do not edit while listing.

1. **Structure declarations and manual-style intros** — sentences that announce what the text is about to do ("まず〜から見ていきます", "ここでは〜について述べます", section recaps). Headings already do this job. The Japanese fragment-then-label variant belongs here too: a short fragment followed by a summary declaration ("実体験と数字で確かめる。それがこの連載の糸です") reads as AI-generated in Japanese even when the metaphor is the author's own. Merge it into one plain sentence that states the point directly ("この連載は実験と数字で確かめるのが本筋です").
2. **Markdown leftovers** — symbols, list markers or emphasis that survive into prose contexts where they do not belong.
3. **Negative parallelism** — 「Aではなく、Bだ」 / "not X, but Y". One instance is a rhetorical choice; a draft built from stacked instances is a tell. The whole-piece version (every section pivoting this way) is the strongest single signal.
4. **Automatic triads** — three equal-length phrases or items in a row, produced by rhythm rather than by content. Also watch the shallow-analysis tail appended to sentence ends ("〜の重要性を示しています", "highlighting its importance…").
5. **Paragraph-head connectors on repeat** — 「ただ、」「つまり、」「一方で、」「しかし、」 opening paragraph after paragraph, and every paragraph following the same internal flow.
6. **Abstract words plus escape hatches** — 「一概には言えませんが」「〜と言えるでしょう」「〜ではないでしょうか」 closings, 「重要です」 without a concrete stake, importance inflation (a small thing called a turning point or a lasting legacy), and unnamed attribution ("専門家によると" with no expert).
7. **Clichéd metaphors nobody says aloud** — compass/wheels-type pairings （信頼の羅針盤、車の両輪）, and any metaphor that decorates instead of explaining.
8. **Uniform length** — sentences clustered in one narrow length band, paragraphs all the same size, the same sentence ending three or more times in a row. Human prose has burstiness: short fragments next to long runs.
9. **Japanese formula openers and padding** — 「近年、〜が注目されています」 openings, 「以下の点が挙げられます」 preambles, 「〜することで、〜することができます」 redundancy, 「いかがでしたか」 closings.
10. **English AI-vocabulary clusters** (English drafts) — delve, landscape, tapestry, underscore, showcase and their kin appearing together; copula avoidance (serves as / features instead of is / has); synonym cycling for the same referent.
11. **No author in the text** — no first-hand fact, no number the author measured, no opinion the author would defend. This is the root tell; the others are symptoms.
12. **A personal observation inflated into a universal law** — the draft states the author's small realization as a fact about the world ("ヒラメキが生まれたのはいつもスマホのない場所でした"). AI prose generalizes; human prose keeps the claim at the scale of what the author actually noticed. The human form reports the realization itself: "スマホが手元にない時にヒラメキが生まれるんだという気づきがありました" — the claim stays inside the author's own understanding (subjectification), so it neither lectures the reader nor overstates the evidence.
13. **Detached conjecture** (Japanese) — 「のでしょう」 presents an inference as objective probability with the author standing one step back, in a literary narrator's register. The author's form owns the judgment: 「んだと思います」. Same family as item 12: place the claim on the author's side, not the world's.
14. **Re-counting a set just listed** (Japanese) — after enumerating items, the draft totals them up ("この3つです"). The enumeration already says it; the total is scaffolding. Fold the items into one statement or let the list stand.
15. **Restating the same claim across paragraphs** — each paragraph is locally fine, but the same claim appears twice: once as a body statement and again as the closing line, or in two neighbouring paragraphs as statement and restatement. The repetition flattens both. Keep the closing instance and cut the earlier one, or merge the pair into the stronger form. (Observed 2026-12-05, when the author deleted two whole paragraphs for saying what their neighbours already said.)

## Step 2: Count, then cut from the most frequent

- Count occurrences of each tic. Fix the most frequent first; a draft rarely needs every category repaired.
- Rewrite only the narrative layer: openings, transitions, impressions, closings, and headline phrasing. Keep the structure, the data and the measurements exactly as they are — precision there is not the problem.
- Negative parallelism: state the positive side directly and drop the negation scaffold.
- Triads: break them into one, two, or four items, whichever the content actually has.
- Each abstract word: replace with one number, one proper noun, or one first-hand fact. One per passage is enough.
- Vary sentence endings and lengths deliberately: allow fragments and 体言止め next to full sentences. But do not chop mechanically — in Japanese, a fragment that exists only to vary the rhythm reads as its own tell, and two short declaratives often read more human merged into one natural sentence with 「が」. Vary the length because the content breathes that way, not to fill a quota. The same applies to endings that trail off unfinished (a list item left hanging, "車の運転中も。"): that is the author's spoken voice, not an error — do not complete it into a tidy full sentence. Note the language asymmetry: the "short punchy sentences" advice is imported from English writing guidance. Japanese writers naturally run long, chaining clauses with 「が」「ので」「て」; in Japanese, a draft of uniformly short sentences can itself be the tell, and a long merged sentence is often the human form. The same asymmetry governs conclusion placement: English rhetoric front-loads the claim and follows with evidence, while Japanese discourse naturally defers the judgment to the end, after the facts. A Japanese draft that opens with its evaluation ("我ながらよく書いたと思います。noteの記事は19本…") reads as translated, and slightly boastful; the author's form lists the numbers first and lets the judgment land last ("…4本公開した日もあり、我ながらよく書いたと思います"). Framing markers that set the viewpoint （振り返ると） still go first; evaluative conclusions go last.
- Keep at least one wobble — a 「たぶん」 or 「経験上」 where the author genuinely is unsure, or one digression. Removing every hedge produces the opposite template. Judgment call: decisive claims where the author has grounds, honest wobble where they do not.
- The first three lines and the last three lines should be in the author's own words wherever possible, and the piece should end on a decision, not a summary.
- Japanese drafts: keep punctuation minimal. Drop 読点 that only mark clause joints the reader can parse unaided; keep the ones that carry structure (enumerations, number lists). Comma-dense prose is itself a translated-manual tell.
- Japanese drafts: do not split sentences the English way. The "〜のとき、〜でした" two-part frame (time clause, then main clause, like English "when X, Y happened") is not how this author writes; fold the timing into one flowing statement instead of staging it as a separate clause.
- Japanese drafts: do not explain terms the reader already knows. A mid-essay definition ("Teamsは会社のチャットツールなんですが…") is a manual tell; the author's own edit deleted it and let the context carry the meaning. Explain only what a general reader genuinely cannot be assumed to know, in one short gloss.
- Japanese drafts: front-load the framing word. Put the viewpoint marker （振り返ると、思えば） at the head of the sentence and let the content follow in one flow, instead of stacking subordinate clauses and appending the viewpoint at the end.
- Japanese drafts: match the author's spoken register. Prefer 「でいうと」 over the formal conditional 「でいえば」; prefer state forms for conditions （縛られています over 縛られます）. Connectors are not banned: a 「でも、」 at a genuine turn is the author's voice — the tic is mechanical repetition, not use. When listing examples rather than an exhaustive set, 「や」 is softer than 「と」. Strip jargon residue from metaphors (e.g. 読み書き read/write is developer-speak); keep only the property the reader needs. Put a blank line between a general explanation and its personal application.

## Step 3: Verify

- Read the revised draft aloud (or simulate it): any sentence that sounds like a manual being read out goes back to Step 2.
- Re-run the Step 1 list against the revision. New tics introduced by the fixes (a fresh triad, a new "not X but Y") count as failures.
- Check meaning preservation: compare the facts, numbers, names and claims between the original and the revision. The narrative layer may change freely; a changed number, a dropped fact, or a claim that got softer or stronger is a failure and goes back to Step 2.
- Hand over the revision together with the list of what was cut and why. The author judges the voice; the skill only guarantees the tics are gone.

## English drafts: observations from the 2026-12-05 review cycle

The English side was out of scope when this skill was written. Two external review rounds on "The AI Trap for Intermediates" (Medium) produced a first set of English tells, recorded here as observations, not yet a full pass:

- **Aphorism density at section ends.** One flat, quotable line closing a section is a signature; one at the end of *every* section is a template. Keep the load-bearing one ("You can only filter what surfaces.") and fold the rest into the preceding sentences.
- **Staccato runs.** In English, a chain of short declaratives reads as AI cadence — the mirror image of Japanese, where the chained long sentence is the human form. Merge some short sentences; let a longer one carry a thought sometimes.
- **Maxim-style headings.** Headings that all read as proverbs feel designed. Mix in an episode-based heading ("The 'OK' That Meant Nothing") so the outline does not look pre-drawn.
- **Preview sentences.** "In the story I will tell below…" is the English form of the structure declaration (Step 1, item 1): it announces instead of telling, and duplicates the later passage. Cut it.
- **Pronoun drift after edits.** A fix written in "you" pasted next to the author's "I" stands out ("I just stop updating it" → "you stop learning"). The Step 3 verification now includes checking subject consistency across edited joins.
- **One metaphor per piece.** cliff / ground / line / safety net / loop in one essay reads as decoration. Keep the spine metaphor, flatten the rest into plain words.
- **Clichéd reader address.** "If this sounds familiar…" is a stock bridge. A concrete "you" inside a fact ("the final decision-maker is you") does the same work without the template.
- **Over-polishing is itself a tell.** The last review's advice was to stop: past a point, more smoothness reads as more AI. This is the English counterpart of "keep at least one wobble."

Reviewer disagreement rule, from the same cycle: when two reviewers split on a line that is the author's own words, the author's words stay.

## Where this runs

- Japanese drafts: at the local-md polish stage, before the note editor (pairs with the note draft publishing workflow).
- English drafts: a first set of tells is recorded in the section above (2026-12-05, from one real review cycle). It is an observation list, not yet a full pass on the level of the Japanese steps.
- Translated versions (Korean, Vietnamese): apply the structural items (declarations, triads, uniform length, author presence); language-specific formulas differ and are covered by each platform skill.

## Done when

- The tic list was made from this draft itself and counted; the most frequent tics were cut first.
- Meaning preservation is verified: numbers, names, facts and claims match the original.
- At least one genuine wobble or digression survives; the text was not polished into the opposite template.
- The revision is handed over with the list of what was cut and why.
