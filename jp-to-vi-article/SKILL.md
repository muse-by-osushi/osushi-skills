---
name: jp-to-vi-article
description: "Rebuilds a Japanese article as a Vietnamese article for Viblo instead of translating it. Vietnamese is the main line; titles take the topic-plus-colon or question form with part numbers, the voice is the first-person of a personal experiment report, measured values go in tables, tags are four or five broad terms, and the piece is built to be bookmarked rather than voted on. At every fork with several real candidates it stops and lets the writer choose. It converts into the form Vietnamese readers prefer; whether the piece gets read depends on the source article's substance, which no conversion can supply."
---

# Rebuild a Japanese Article as a Vietnamese Article for Viblo

## What this skill does and does not promise

- Treat this skill as a conversion into the form Vietnamese developer readers on Viblo prefer, nothing more. It reshapes a Japanese article's title, structure and register so the piece reads as a native Viblo post, not as a translation.

- Expect the source article's own substance to decide the outcome. First-hand experience, real numbers and a claim worth making carry a piece, and no conversion can supply them when they are missing.

- Never present a rebuilt article as guaranteed to be read or liked. A newborn post on Viblo normally sits at a few dozen views with zero votes and zero comments, and even Editors' Choice pieces have a median of 15 votes. Say plainly that the conversion improves the fit, and the material does the rest. Do not judge a first post by its votes.

## Choose Vietnamese as the main line

- Write the Viblo version in Vietnamese. Viblo officially supports three posting languages (Vietnamese, English, Japanese), but the readership is overwhelmingly Vietnamese. A Japanese version is legitimate, yet its readers skew toward Vietnamese engineers learning Japanese. An English version is possible, but foreign accounts' English posts sit on the same shelf as SEO mass-produced articles (reputation 0–4, tens of views, zero votes), so a first post in English risks being read as one of those.

- The author's experiment reports travel well in Vietnamese because their body is numbers and tables, which lose little in translation. Keep every measured figure exactly as measured. Do not round, convert or embellish figures to make them read better in Vietnamese.

- Viblo is run by Sun Asterisk (Sun*), a Japanese company, and Japan-bound offshore development is a large share of Vietnam's IT work, so Japanese engineers' writing has a natural point of contact with this readership. That affinity is a reason to write for Viblo, not a claim that the piece will be read.

## Disclose who is writing, at the top

- Open with the greeting readers expect — "Xin chào các bạn" — plus one or two lines of self-introduction in the first real article. Do not publish a standalone self-introduction post; the established pattern is to embed the introduction at the top of a technical article.

- State in the opening lines that the author is a Japanese engineer and that this is the Vietnamese version of a Japanese article, and link the Japanese original. Viblo has an established custom of citing sources at the end ("Nguồn:"), and no confirmed fixed custom for disclosing AI translation was found, so follow the source-citing culture: disclose the original and the author's position up front.

- When the piece involves the author's personal AI agent, say plainly that the author uses Muse as that agent. That fact is part of the author's position, not an advertisement.

## Decide the title first

- Start from the Vietnamese title, before touching the body. There is no optimal length band on Viblo: hit articles run from about 25 to about 129 characters with a median near 55. Do not import Velog's 16–35 character rule.

- Prefer one of two safe forms: "topic + colon + list of contents" (the standard for serious Vietnamese technical pieces, e.g. "LLM Agents: kiến trúc, framework và ứng dụng thực tế"), or the experiment's question stated as-is. Putting a measured number in the title fits this author's style and is safe.

- Put the series part number in the title when the piece belongs to a series — (P1), phần 1, Part 1 — because numbering in the title is a strong Viblo convention.

- Avoid guide / introduction forms ("how to use … — an in-depth guide", "intro to …"). That shape overlaps with the look of mass-produced SEO articles on Viblo.

- Keep the topic keywords in the title. A title with no keyword loses its catch.

## Rebuild the structure instead of translating

- Write in the first person as "mình", the standard casual first person for personal pieces on Viblo. Keep the first-person experiment-report voice; it maps directly onto Viblo's personal-article grammar.

- Open with a short summary and a bullet list of key points (TL;DR) where the piece supports it. New posts run a median of about 6–8 minutes' reading time, and curated pieces run longer (median about 18 minutes), so a full-length Japanese original (several thousand characters) is not short for Viblo. Do not pad to reach a length.

- Put measured results in tables. Comparison tables in Markdown are frequent on Viblo, and the author's "measured values in a table" style fits that culture directly. Code blocks (code and ASCII diagrams) are frequent too; use them where the experiment has them. Long pieces typically carry 2–4 images inside the body.

- Mind the line-break quirk: Viblo's editor uses hard line-breaks, so a single newline is a line break, unlike note and Velog. Check the converted draft for unintended breaks before saving.

- There is no cover-thumbnail culture on Viblo: no thumbnail mechanism was observed in the feed cards or at the top of articles, and images go inside the body. Do not spend effort on a custom thumbnail for the Viblo version.

- Create a series from the first post and file the article in it, so the experiment log accumulates as one thread. The "episode 0 = series introduction" form exists as its own genre (e.g. a "[JavaNet p0]"-style prefixed intro stating the purpose and the table of contents to come), so the first post can be a series introduction plus the first experiment.

## Tag for the platform

- Use four or five tags. Mix broad terms readers actually follow with one specific term: AI (about 800 posts), LLM (about 340), Machine Learning, Artificial Intelligence, AI Agent, plus one term specific to the piece. AI-related tags are fragmented across several near-synonyms with no single correct tag, so listing several broad ones matches how the platform actually works.

- Tags are followable and new posts surface on followers' home feeds, so leaning toward tags with more followers has some value, but per-tag follower counts were not measured in the December 2026 survey.

## Apply the practical rules

- Leave the Muse referral code out of the Vietnamese version. (Author's standing rule, not a platform rule: the code lives only in the author's Japanese note articles.) A link to the author's public skill collection on GitHub is natural only where it fits the context, as the place where the author's working tools actually live.

- Aim at bookmarks, not votes. On Viblo, bookmarks (clips) are the working currency: hit pieces often carry more bookmarks than votes, a bookmark is worth +3 Reputation, and a "useful article to save" is what gets kept. Build the piece so a reader wants to save it — measured values, a comparison table, a procedure that can be reused.

- Set expectations by the platform's own scale: a first post at tens of views, 0–2 votes and 0 comments after a few days is the normal line, and growth comes through search over months. Do not rework a post because its first-day numbers are quiet.

- Know the systems but do not chase them: Trending is assigned automatically by the system from recent views, votes, bookmarks and comments, and is a result, not a target. Editors' Choice is human-curated and a review can be requested from Feedback, but it is not a first-post target. Reputation does not gate posting — new accounts' articles flow into the new feed immediately — so there is no level to grind before publishing. Downvotes exist and the displayed vote count is a net score, so a −1 is possible and is not a malfunction.

- When a fork has more than one real candidate, such as the title, the spine contrast or the closing line, stop and present the candidates with a one-line note on each, mark a recommendation, and let the writer choose before building on it.

## Hand over for review

- Polish the Vietnamese draft as a local markdown file first and show it to the user, with a Japanese rendering of the title and any lines the user is likely to want to check, before any work in the Viblo editor.

- Save the draft in the Viblo editor with its tags and series as one set, and leave the publish button to the user unless the user asks you to publish. Confirm the draft-saving behaviour in the editor, because it was not confirmed from outside a logged-in session.

## Websites

- [Viblo](https://viblo.asia/) for drafting and publishing the Vietnamese version.

## Alternatives for better results

- Keep the Japanese note version as the volume line and rebuild only the strongest pieces in Vietnamese, instead of converting everything.

- The sibling skills jp-to-en-article and jp-to-ko-article cover the same conversion toward English for Medium and Korean for Velog; the three share the spine (title first, rebuild instead of translate, writer chooses at forks) and differ in the target platform's conventions. The Vietnamese version's closest relatives are the jp-to-ko skill's disclosure and series rules, with Viblo's bookmark culture and title conventions in place of Velog's like-based ones.

## Research basis

- The Viblo figures in this skill (normal first-post ranges, the Editors' Choice vote median of 15, bookmark and Reputation behaviour) come from the author's survey of 2026-12-04: the Viblo new feed, Editors' Choice pieces, popular tag pages and the platform's own FAQ and reputation pages, read the same day the skill was written. These figures are observations from that surveyed sample — correlations, not guaranteed effects. Platform behaviour changes; re-survey before leaning on the numbers.

## Done when

- The writer chose the title from presented candidates (topic-plus-colon or question form, with a part number for a series).
- Measured values sit in tables and are unchanged from the source.
- The greeting and the source disclosure are in place, and four or five broad tags are set.
- No referral code is included, and the stated expectations match the platform's normal first-post ranges.
