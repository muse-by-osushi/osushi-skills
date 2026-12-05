# Common Specification (SPEC)

[日本語](SPEC.md)

The shared format every skill in this repository follows. New skills are written to this spec.

## Metadata

- Every `SKILL.md` opens with frontmatter: `name` (matching the folder) and `description` (what it does and when to use it, including trigger phrases in the languages that have them).

## Required sections in SKILL.md

1. **The premise**: what the skill promises and does not promise. Anything it cannot guarantee is stated as such.
2. **The procedure**: how a run goes.
3. **Done when**: a checklist defining completion.
4. **Research basis** (only for skills carrying survey numbers about a platform): the survey date, method and sources.

## Input and output

- Drafts and deliverables are built as local files (Markdown) and shown to the writer first. Work in external editors or publishing comes after.
- Outward, committing actions (publishing, sending) belong to the writer by default. The skill's job ends at a saved draft.
- Numbers, names and facts are never altered by conversion or polishing. When a change seems necessary, the writer is asked.

## State and resume (interview skills)

- Progress lives in the draft file as a state list: each topic marked answered, unanswered, or to-confirm.
- Answers carry a certainty mark (confirmed fact vs the answerer's estimate). An estimate is never rewritten as a fact.
- On resume, read the state list first and ask only what is unanswered.

## When information is missing or contradictory

- Never fill a gap by guessing. Missing information stays as "to-confirm"; contradictions are surfaced as contradictions.
- At a fork with several real candidates (title, structure, closing), stop, present the candidates with a recommendation, and let the writer choose.

## Usage records

- After a real use, append one line to [USAGE.md](USAGE.md): date, skill, purpose, outcome, whether corrections were needed.
- Records are improvement material, not advertising. Failed runs are recorded too.

## Tests

- The test-case format and how to run the checks are defined in [tests/README.md](tests/README.md). Layer 1 (static checks) is implemented; layer 2 (LLM evaluation) has its case format defined, with the runner still to come.
