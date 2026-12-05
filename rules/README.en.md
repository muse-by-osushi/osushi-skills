# Rules

If a skill is a procedure manual the AI picks up when needed, a rule is a
standing promise that stays in effect all the time.

- **Command**: something a person invokes each time. It runs only when invoked
- **Skill**: a procedure the AI follows when the situation calls for it
- **Rule**: an instruction the AI always follows, without being invoked

Each rule lives in its own file, as a copy-paste-ready sentence plus the
reason it works. Paste it into your CLAUDE.md, rules file, or custom
instructions.

## Rules

| Rule | What it does |
|---|---|
| [propose-saving-corrections](propose-saving-corrections.en.md) | When the user's correction is apt and reusable, the AI itself proposes saving it as a rule or memory |
| [verify-referenced-sources](verify-referenced-sources.en.md) | When writing about what a referenced source contains, open the source and check it first instead of writing from assumption |
| [ask-one-question-at-a-time](ask-one-question-at-a-time.en.md) | When asking for a decision or a reply, ask only one question at a time, so a short answer cannot be matched to the wrong question |
| [propose-skill-extraction](propose-skill-extraction.en.md) | When long-term memory accumulates know-how that could stand alone as a procedure, the AI itself proposes moving it into a skill; facts and the reasons behind decisions stay in memory |

## License

MIT (see LICENSE)
