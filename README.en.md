# osushi-skills

A collection of skills that extract knowledge from people's heads through
interviews.

Answer an AI's questions, and you get a handover memo or an onboarding
checklist. This repository collects skills built around that idea.

## Skills

| Skill | What it does |
|---|---|
| [handover-interview](handover-interview/) | Builds a job handover memo by interviewing you, one question at a time |
| [onboarding-interview](onboarding-interview/) | Interviews all existing team members and merges the results into an onboarding checklist |
| [praise-craft](praise-craft/) | The reaction craft for interviews: praise rotation, forbidden categories, and a closing ritual |

## Writing

| Skill | What it does |
|---|---|
| [jp-to-en-article](jp-to-en-article/) | Rebuilds a Japanese article as an English article instead of translating it: title first, inverted structure, and the writer chooses at each fork |
| [jp-to-ko-article](jp-to-ko-article/) | Rebuilds a Japanese article as a Korean article for Velog instead of translating it: translation disclosed up front, question or number titles, and the writer chooses at each fork |
| [jp-to-vi-article](jp-to-vi-article/) | Rebuilds a Japanese article as a Vietnamese article for Viblo instead of translating it: Vietnamese as the main line, topic-plus-colon titles, and aiming for a measured article worth bookmarking |
| [de-ai-writing](de-ai-writing/) | Detection and repair for the "AI feel" in drafts: count the tics, cut from the most frequent, and keep claims on the author's side, with a note that the tics and the fixes differ between Japanese and English |

## Rules

If a skill is a procedure manual, a rule is a standing promise.
[rules/](rules/) holds always-on instructions for the AI, one per file.

| Rule | What it does |
|---|---|
| [propose-saving-corrections](rules/propose-saving-corrections.en.md) | When the user's correction is apt and reusable, the AI itself proposes saving it as a rule or memory |

## Background

handover-interview was first published as a standalone repository
(https://github.com/muse-by-osushi/handover-interview) and listed on
Agensi, a skills marketplace. This repository is the collection edition,
with related skills as folders.

## License

MIT (see each folder's LICENSE)
