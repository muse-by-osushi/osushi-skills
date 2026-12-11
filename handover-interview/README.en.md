[日本語](README.md) | English

# handover-interview

An Agent Skill (for Claude Code and compatible agents) that builds a job handover memo by interviewing you. You answer; the AI writes.

## Why

Handover documents fail for structural reasons, not lack of effort:

- The person leaving cannot list what they know — most of it is tacit knowledge.
- The successor cannot know what they will need until something actually breaks.
- So handover docs end up as system diagrams and procedure lists, while the part that matters most — judgment calls for when things go wrong — goes missing.

This skill replaces *writing* with *answering*. The AI does not get tired of asking questions, and scenario-style prompts ("What happens if this goes down at night?") are good at pulling tacit knowledge out.

## Install & use

1. Copy `SKILL.md` from this repository into a `handover-interview` folder in your skills directory.
   - For Claude Code: `~/.claude/skills/handover-interview/SKILL.md`
   - Optionally install the companion skill [`praise-craft`](../praise-craft/) alongside it for the full version of the interview reactions (praise rotation, closing ritual). Without it, the summary rules inside `SKILL.md` still apply.
2. Tell your agent: "Help me prepare my handover."
3. The interview runs through six blocks:
   1. Inventory of work (recurring tasks, and what only you do)
   2. Incident scenarios (night-time failures, the worst past incident)
   3. Judgment calls (unwritten rules, past mistakes)
   4. People and contacts (who to ask for what, escalation order)
   5. Access and locations (where things live — never the secrets themselves)
   6. Warnings for the successor (first pitfalls, dangerous dates)
4. You get `handover-memo.md`, ordered by what the successor will need first under pressure: incidents and judgment, then daily work, then reference information.

Progress is saved to `handover-draft.md` along the way, so the interview can pause and resume.

## Using it with ChatGPT / Gemini / Copilot

Chat AIs without a skills system work too: copy everything in [`PROMPT.en.md`](PROMPT.en.md) (Japanese: [`PROMPT.md`](PROMPT.md)) and paste it as the first message of a new chat. To avoid pasting every time, register it as the instructions of a Custom GPT (ChatGPT) or a Gem (Gemini).

GitHub Copilot supports the skills/plugin format, so it can be installed the same way as Claude Code.

## Notes

- The save location for the draft and memo is agreed at the start of the interview. The draft contains contacts and incident history, so keep it outside Git repositories to avoid accidental commits.
- The skill never asks for passwords or secrets themselves — only where they are managed and who issues them.
- Answers may contain employer-confidential information. Handle the resulting memo accordingly; deciding its sharing scope is your responsibility.

## License

MIT
