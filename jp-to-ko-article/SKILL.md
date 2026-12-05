---
name: jp-to-ko-article
description: "Rebuilds a Japanese article as a Korean article for Velog instead of translating it. Decides the Korean title first (16-35 characters, question or number forms), discloses the translation up front, writes in the first person with questions in the body, uses four or five broad tags, and saves the draft in the Velog editor with tags, series and thumbnail as one set, leaving the publish button to the writer. At every fork with several real candidates it stops and lets the writer choose. It converts into the form Korean readers prefer; whether the piece gets read depends on the source article's substance, which no conversion can supply."
---

# Rebuild a Japanese Article as a Korean Article for Velog

## What this skill does and does not promise

- Treat this skill as a conversion into the form Korean developer readers on Velog prefer, nothing more. It reshapes a Japanese article's title, structure and register so the piece reads as a native Velog post, not as a translation.

- Expect the source article's own substance to decide the outcome. First-hand experience, real numbers and a claim worth making carry a piece, and no conversion can supply them when they are missing.

- Never present a rebuilt article as guaranteed to be read or liked. Velog's AI tag alone holds over 15,000 posts and new AI posts often sit at zero likes, so a first post landing in the 0–8 like range is normal, not a failure. Say plainly that the conversion improves the fit, and the material does the rest.

## Disclose who is writing, at the top

- Velog has an established custom of disclosing translation: translated posts mark it up front, often with the original link. Follow it. State in the opening lines that the author is a Japanese engineer writing with AI translation help, and link the Japanese original when one exists.

- Do not publish a standalone self-introduction post; no such first-post culture was confirmed on Velog. Embed two or three lines of self-introduction at the top of the first real article instead, together with the translation disclosure.

- When the piece involves the author's personal AI agent, say plainly that the author uses Muse as that agent. That fact is part of the author's position, not an advertisement.

## Decide the title first

- Start from the Korean title, before touching the body. Aim for 16–35 characters, the band that performed best in a 1,000-post trending analysis.

- Prefer a question form or a number form. A question title for an experiment reads like: AI 코드리뷰, 페르소나보다 반복이 나았을까? (AI code review: did repetition beat personas?)

- Avoid roundup-style titles built on 총정리 (complete summary), 가이드 (guide) or 입문 (introduction); they averaged the lowest likes in the same analysis.

- Keep the topic keywords in the title. A title with no keyword loses its catch.

## Rebuild the structure instead of translating

- Write in the first person and let questions appear in the body. In the trending analysis, high-response posts used the first person about three times as often and question marks about four times as often as low-response posts.

- Aim for roughly 7,000 Korean characters of body as a reference point: high-response posts averaged about 7,700 characters against about 5,400 for low-response ones. Do not pad to reach it; measured data and tables fill length honestly.

- Put measured results in tables. The genre that fits this author on Velog is the directly-measured experiment: state what was run, how many times, and what the numbers were.

- Use around six images, and always set a custom thumbnail. Top posts on Velog almost all carry a custom thumbnail rather than the default.

- Create a series from the first post and file the article in it, so the experiment log accumulates as one thread.

## Tag for the platform

- Use four or five tags. Prefer broad terms readers actually follow: 개발자 (developer), AI, LLM, 코드리뷰 (code review), AI-Agent.

- Do not lead with tool names as tags. In the trending analysis, tool-name tags such as MCP, agent and codex averaged far lower than broad terms.

## Write in the Korean register

- Korean developer posts mix polite 해요체, formal 입니다체 and plain declarative endings; no single norm was confirmed. The common thread in posts that travel is a first-person voice that asks questions, not a particular ending style. Pick one ending style and keep it consistent within the piece.

- Translate Japanese technical terms into the terms Korean developers actually use, and keep product and tool names in their original spelling.

- Keep the source article's numbers exactly as measured. Do not round, convert or embellish figures to make them read better in Korean.

## Apply the practical rules

- Leave the Muse referral code out of the Korean version. (Author's standing rule, not a platform rule: the code lives only in the author's Japanese note articles.)

- Do not build the posting plan around a weekday or time-of-day rule. The one circulating claim (Tuesday 20:00 KST) rests on a single person's unverified analysis whose own test posts did not reproduce it; post when the piece is ready.

- When a fork has more than one real candidate, such as the title, the spine contrast or the closing line, stop and present the candidates with a one-line note on each, mark a recommendation, and let the writer choose before building on it.

## Hand over for review

- Polish the Korean draft as a local markdown file first and show it to the user, with a Japanese rendering of the title and any lines the user is likely to want to check, before any work in the Velog editor.

- Save the draft in the Velog editor with its tags, series and thumbnail as one set, and leave the publish button to the user unless the user asks you to publish.

## Websites

- [Velog](https://velog.io/) for drafting and publishing the Korean version.

## Alternatives for better results

- Keep the Japanese note version as the volume line and rebuild only the strongest pieces in Korean, instead of converting everything.

- The sibling skill jp-to-en-article covers the same conversion toward English for Medium; the two share the spine (title first, rebuild instead of translate, writer chooses at forks) and differ in the target platform's conventions.

## Research basis

- The Velog figures in this skill (the 16-35 character title band, first-person and question-mark rates, tag behaviour) come from the author's survey of 2026-12-03: roughly 1,000 Velog trending posts, comparing high-response and low-response posts on title length, person, question marks and tags. These figures are correlations across the surveyed posts, not guaranteed effects: a title inside the band or a first-person voice does not by itself produce the response. Platform behaviour changes; re-survey before leaning on the numbers.

## Done when

- The writer chose the Korean title from presented candidates, inside the 16-35 character band.
- The translation is disclosed up front, and the measured values are unchanged from the source.
- Four or five broad tags are set; no tool-name tag leads.
- The draft is saved in the Velog editor with tags, series and thumbnail as one set, and the publish button is left to the writer.
