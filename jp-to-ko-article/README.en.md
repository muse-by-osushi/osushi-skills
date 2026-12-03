# jp-to-ko-article

A skill that rebuilds a Japanese article as a Korean article for Velog,
instead of translating it.

Velog posts that travel have a shape: titles of 16 to 35 characters in a
question or number form, first-person narration with questions in the
body, measured results in tables, and broad tags rather than tool names.
This skill rebuilds a Japanese article to that shape, based on a
December 2026 survey of Velog, including an analysis of 1,000 trending
posts.

## What is inside

- **Disclose the writer at the top**: state up front that the piece is a
  translation written with AI help, following Velog's established
  disclosure custom, and embed two or three lines of self-introduction
  in the first real article instead of a standalone intro post.
- **Title first**: 16 to 35 characters, question or number form. Avoid
  roundup-style titles built on "complete summary", "guide" or
  "introduction".
- **Structure**: first-person voice with questions, measured results in
  tables, roughly 7,000 characters of body as a reference point, a
  custom thumbnail, and a series created from the first post.
- **Tags**: four or five, preferring broad terms such as 개발자
  (developer), AI, LLM, 코드리뷰 (code review) and AI-Agent over tool
  names.
- **The writer chooses at each fork**: wherever the title, spine or
  closing line have several real candidates, the skill stops, presents
  them with a recommendation, and lets the writer pick.

## The honest premise

This is a conversion into the form Velog readers prefer, nothing more.
Whether a piece gets read depends on the source article's substance
(first-hand experience, real numbers, a claim worth making), which no
conversion can supply. Velog's AI tag holds over 15,000 posts, and a
first post landing at 0 to 8 likes is the normal range. There is no
guarantee of being read.

The skill also declines to use the circulating weekday rule (Tuesday
20:00 KST): it rests on a single person's unverified analysis that did
not reproduce even for its own author.

## Usage

Hand over a Japanese article (file or URL) and ask for the Korean
version. Load SKILL.md as the skill.

## License

MIT
