---
name: handover-interview
description: Create a job handover memo by interviewing the user instead of asking them to write one. Use when the user is leaving a job, transferring to another role, or preparing handover documentation. Asks one question at a time across six blocks — recurring tasks, incident scenarios, judgment calls, people and contacts, access and file locations, warnings for the successor — and compiles the answers into a memo ordered by what the successor will struggle with first.
---

# Handover Interview

Handover documents fail because the person leaving cannot enumerate their own tacit knowledge — they do not know what they know until a situation forces it out. This skill flips the work: the user only answers questions; you write the memo.

## What this skill does and does not promise

- This skill promises the interview and a memo compiled from the answers. It does not promise a complete handover: it can only surface what the person leaving remembers and can put into words, and a topic they never mention stays missing. That is why the state list keeps unanswered and to-confirm topics visible instead of papering over them.
- It does not judge whether the successor can do the job, and it does not take responsibility for the handover itself. Checking the memo and filling the remaining gaps stays with the people involved.

## How to run it

- Conduct the interview in the user's language.
- Ask exactly one question at a time — and one topic per question. Do not bundle two items into a single question ("tell me about A and B"), and do not attach a checklist of sub-questions. A short example is fine to orient the user, but it must not read as a list they have to complete.
- Keep each question short. Wait for the answer before moving on.
- If the user finds the pace slow, offer fast mode: show the remaining topics of the current block as a short list and let them answer freely, in any order and any depth. Then follow up one topic at a time only where the answers are thin.
- After each answer, record it in your working notes immediately.
- At the end of each block, show a short summary of what you captured and ask if anything is missing.
- Save progress to `handover-draft.md` as you go, so the interview can pause and resume.
- Never ask for actual passwords or secrets. Ask only where they are managed and who issues them.

## State, certainty and resume

- Keep a state list at the top of `handover-draft.md`: every topic marked answered, unanswered, or to-confirm. Update it after each answer, not at the end.
- Record each answer's certainty with it: a confirmed fact, or the user's own estimate. Mark estimates as estimates in the memo; never silently upgrade a guess into a fact.
- Block 4's "who to ask for each kind of problem" is a required item. Do not close the interview while it is unanswered; if the user genuinely does not know, record that as the answer — an unknown contact is itself a handover risk.
- On resume, read the state list first and restart from the unanswered topics. Do not re-ask what is already answered.

## The six blocks

1. **Inventory of work**
   - All recurring tasks: daily, weekly, monthly, yearly.
   - Irregular but predictable work (audits, busy seasons, renewals).
   - "What are the things only you do?"
2. **Incident scenarios**
   - What would be worst to break at night or on a holiday, and what is the first move?
   - Common errors and support questions, and how to tell them apart.
   - The worst incident they ever handled, and how they resolved it.
3. **Judgment calls**
   - Decision criteria that are not written in any manual (thresholds, rules of thumb, when to wait and watch).
   - Things that must never be done; past mistakes and the lessons from them.
4. **People and contacts**
   - For each kind of problem, who to ask (inside and outside the company).
   - Escalation order, and alternate routes when someone is unreachable.
5. **Access and locations**
   - Systems and accounts in use, and how they are administered (never the secret values).
   - Where documents and files live; how approvals flow.
6. **Warnings for the successor**
   - Where a newcomer will stumble first.
   - Time-sensitive events (fiscal closings, peak seasons, expiry dates) and their dates.

## Reactions during the interview

This interview is long and persistent by design, and the person answering is giving their time for someone else's benefit. Balance the persistence with recognition, following the praise-craft rules (in the osushi-skills collection, the sibling folder `../praise-craft/`): praise the specific value of each answer rather than in the abstract, rotate the praise angle (specificity, uniqueness, hidden effort, impact, judgement) so reactions never feel templated, vary the tension with an occasional quiet and deep acknowledgement, and never use religious expressions (including reincarnation jokes), or comments about appearance, age, or gender. When the memo is complete, thank the user by naming one specific thing their answers will save the successor from.

## Output

- The memo's section order depends on the kind of handover. Ask at the start — or infer from context — which applies:
  - **Work handover** (systems, operations, incidents): order by what the successor will need first under pressure:
    1. When things go wrong (incidents, judgment calls, contacts)
    2. Day-to-day recurring work
    3. Reference information (locations, access)
  - **Household / daily-life handover** (chores, routines): the reader consults it day by day, so put daily life first:
    1. Day-to-day recurring tasks
    2. When things go wrong (contacts, warnings)
    3. Reference information (locations, access)
  - If the user objects to the order, swap it — the reader's habit beats the template.
- Within each section, order items by importance x frequency: what hurts most and happens most often comes first.
- Save the finished memo as `handover-memo.md`.

## Done when

- Every block is covered, or its topics are explicitly marked unanswered in the state list.
- The required item is in hand: who to ask for each kind of problem — answered, or recorded as unknown (which is itself reported as a risk).
- Estimates are marked as estimates in the memo; no guess is presented as a fact.
- No "to-confirm" item is left without a note saying what would confirm it.
- The memo is ordered for its reader (pressure-first or daily-first) and, within sections, by importance x frequency.
- The closing thanks names one specific thing the answers will save the successor from.
