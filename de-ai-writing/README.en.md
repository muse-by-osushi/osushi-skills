# de-ai-writing

[日本語](README.md)

A detection-and-repair skill that removes the "AI feel" from AI-drafted prose. Vague instructions like "make it sound human" are banned inside the skill; instead it lists the draft's own tics, counts them, and cuts from the most frequent.

The AI feel lives less in vocabulary than in where claims are placed. AI prose inflates a personal observation into a universal law, declares its structure, and closes with a tidy generalization. Human prose keeps a realization at the size of the realization and owns its judgments. This skill turns that difference into a checklist.

## What's inside

- **List the offenders first**: before editing, surface the draft's own tics — structure declarations, negative parallelism ("not X, but Y"), automatic triads, paragraph-head connectors on repeat, uniform sentence length, no author in the text
- **Count, then cut from the most frequent**: rewrite only the narrative layer (openings, transitions, closings, headline phrasing); keep structure and measurements exact
- **Keep claims on the author's side**: report the realization instead of legislating the law; own conjectures rather than presenting them as objective probability
- **The Japanese/English asymmetry**: short punchy sentences and front-loaded conclusions are English rhetoric; Japanese runs long with chained clauses and defers evaluative judgments to the end. Minimal punctuation; never re-count a list you just listed
- **Guard against over-polishing**: keep at least one wobble or digression; removing every hedge produces the opposite template
- **Verification**: a read-aloud pass and a re-run of the checklist against the revision, delivered with the list of what was cut and why

## The premise

This skill removes stylistic tics. It cannot supply the substance that makes a piece human — first-hand experience, measured numbers, a position worth stating. Without those, no amount of polishing helps.

## Usage

Hand it a draft and ask for an AI-feel check. Load SKILL.md as the skill. Scope: Japanese articles only (decided 2026-12-04). The English tells are a largely different set and are out of scope for this skill.

## License

MIT
