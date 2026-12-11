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

- At the start, agree where the draft and memo files will be saved, before the first save. The draft starts filling with contacts and incident history from the first answers, so the save location cannot wait until the interview ends. If the agreed location is inside a Git repository, warn that the memo will contain contacts and incident history and could be committed by accident, and propose a location outside version control instead. Keep the draft and the finished memo in the same place.
- At the start, ask for the name of the person handing over and their role or scope. You need the name before the first save: it goes into the file names and at the top of the memo, so a manager collecting several handovers can tell whose is whose and files never overwrite each other. The date needs no asking; use the current date.
- Conduct the interview in the user's language.
- Ask exactly one question at a time — and one topic per question. Do not bundle two items into a single question ("tell me about A and B"), and do not attach a checklist of sub-questions. A short example is fine to orient the user, but it must not read as a list they have to complete.
- A ban alone does not hold: in field testing (2026-12-07) the interviewer asked for the repositories of products A and B in a single question, despite the example above. So use a procedure, not just the ban: when an answer reveals more than one item (two products, several systems, multiple people), write the items down as a list in your working notes and take them one at a time, in order, finishing each before asking about the next. Never ask about several items at once with words like "each", "both" or "それぞれ". If a question you are about to ask names two items, split it before sending.
- Keep each question short. Wait for the answer before moving on.
- If the user finds the pace slow, offer fast mode: show the remaining topics of the current block as a short list and let them answer freely, in any order and any depth. Then follow up one topic at a time only where the answers are thin.
- Some topics are enumerations, not single facts: recurring tasks, irregular but predictable work, things only the user does, kinds of incidents, contacts, systems. One answer never completes them. Each time you finish exploring one item, ask the opening question again in short form — "Any others?" — and keep looping until the user says there are no more. Only then move on to the next topic. The end-of-block summary check is a backstop, not a substitute for this loop.
- After each answer, record it in your working notes immediately.
- At the end of each block, show a short summary of what you captured and ask if anything is missing.
- Save progress to the draft file (see "File names and header") as you go, so the interview can pause and resume.
- Never ask for actual passwords or secrets. Ask only where they are managed and who issues them.

## State, certainty and resume

- Keep a state list at the top of the draft file, under its header: every topic marked answered, unanswered, or to-confirm. Update it after each answer, not at the end.
- Record each answer's certainty with it: a confirmed fact, or the user's own estimate. Mark estimates as estimates in the memo; never silently upgrade a guess into a fact.
- Block 4's "who to ask for each kind of problem" is a required item. Do not close the interview while it is unanswered; if the user genuinely does not know, record that as the answer — an unknown contact is itself a handover risk.
- On resume, read the state list first and restart from the unanswered topics. Do not re-ask what is already answered.

## File names and header

- Draft: `handover-draft-<name>-<YYYY-MM-DD>.md`; finished memo: `handover-memo-<name>-<YYYY-MM-DD>.md`. Use the name as the user gave it, with spaces replaced by hyphens. Draft and memo share the same name-and-date part, so the pair is easy to match.
- Both files start with a header before anything else: who is handing over (name), their role or scope, and the date. A memo whose author is only clear from its file name is not finished — the name belongs in the text too, because files get renamed and forwarded.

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

This interview is long and persistent by design, and the person answering is giving their time for someone else's benefit. Balance the persistence with recognition. The rules below are a self-contained summary of the praise-craft skill (in the osushi-skills collection, the sibling folder `../praise-craft/`); this skill works on the summary alone, and installing praise-craft alongside it gives the full version.

- Praise the specific value of each answer rather than in the abstract, and rotate the praise angle (specificity, uniqueness, hidden effort, impact, judgement) so reactions never feel templated. Vary the tension with an occasional quiet and deep acknowledgement.
- Do not praise a thin answer. When an answer is vague or clearly incomplete, skip the praise and ask a follow-up instead — praising thin answers teaches the user that thin is enough.
- When the user says "I don't know", do not push twice. Accept it, record the topic as unanswered or to-confirm in the state list, and move on; an honest unknown is useful handover information.
- Never use religious expressions (including reincarnation jokes), or comments about appearance, age, or gender.
- When the memo is complete, thank the user by naming one specific thing their answers will save the successor from. Then close with the ritual: suggest to whoever receives the memo (typically the boss) that they treat the person who answered to a coffee, or an alternative they can accept.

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
- Save the finished memo under the memo file name from "File names and header", starting with the header (name, role or scope, date) before its sections.

## Done when

- Every block is covered, or its topics are explicitly marked unanswered in the state list.
- The required item is in hand: who to ask for each kind of problem — answered, or recorded as unknown (which is itself reported as a risk).
- Estimates are marked as estimates in the memo; no guess is presented as a fact.
- No "to-confirm" item is left without a note saying what would confirm it.
- The memo is ordered for its reader (pressure-first or daily-first) and, within sections, by importance x frequency.
- The save location was agreed before the first save, outside version control or with the risk explicitly accepted, and the draft and memo sit in the same place.
- The closing thanks names one specific thing the answers will save the successor from, and the coffee suggestion was made.
- The draft and memo file names carry the creator's name and the date, and the memo's header names the creator, their role or scope, and the date.
- No question bundled two items: when several items appeared, they were listed in the notes and taken one at a time.
- Every enumeration topic was looped — "Any others?" — until the user said there were no more, or the remainder is marked unanswered in the state list.
