# osushi-skills

A collection of skills that draw out people's tacit knowledge and shape it
into a form that lands.

Two families live here: "draw out" skills, where answering an AI's questions
produces a handover memo or an onboarding checklist, and "shape and deliver"
skills, which rebuild Japanese articles for other language cultures or strip
the AI feel from a draft.

## Quick start

Each skill ships as a `SKILL.md`. Copy the skill's folder into your tool's
skills directory. The interview skills (handover-interview,
onboarding-interview) work on their own, but installing the companion
[praise-craft](praise-craft/) alongside them gives the full version of the
reaction rules.

- **Claude Code**: place the folder in `~/.claude/skills/<skill-name>/`
  (or `.claude/skills/<skill-name>/` per project) and it loads as a skill
- **Tools without a skills feature (Cursor and others)**: load the
  `SKILL.md` contents as a rule or prompt and it works as a procedure manual

Every skill starts by handing it the material to work on. See each skill's
own README for details.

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

## Common spec and usage records

The format every skill follows lives in [SPEC.en.md](SPEC.en.md), and the record of real uses in [USAGE.md](USAGE.md).

## Background

handover-interview was first published as a standalone repository
(https://github.com/muse-by-osushi/handover-interview) and listed on
Agensi, a skills marketplace. This repository is the collection edition,
with related skills as folders.

## License

MIT (see each folder's LICENSE)
