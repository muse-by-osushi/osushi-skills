# jp-to-vi-article

A skill that rebuilds a Japanese article as a Vietnamese article for Viblo,
instead of translating it.

Viblo posts that travel have a shape: titles in "topic + colon + contents"
form or the experiment's question as-is, part numbers in the title,
first-person experiment reports as "mình", measured results in tables, and
several broad tags listed together. The working currency is bookmarks, not
votes, and a first post at tens of views with 0–2 votes is the normal
range. This skill rebuilds a Japanese article to that shape, based on a
December 4, 2026 survey of Viblo.

## What is inside

- **Vietnamese as the main line**: Japanese posting is officially
  supported but its readers skew toward learners, and English risks
  sitting on the same shelf as foreign SEO mass-produced articles.
  Articles whose body is measured numbers and tables lose little value
  in Vietnamese.
- **Disclose the writer at the top**: open with a "Xin chào các bạn"
  greeting and a few lines of self-introduction, and state that this is
  the Vietnamese version of a Japanese engineer's article, with a link
  to the original — following Viblo's source-citing ("Nguồn:") culture.
- **Title first**: no length rule imported from Velog (Viblo runs about
  25–129 characters, median near 55). Topic-plus-colon form or question
  form, measured numbers in the title, part number in the title. Avoid
  guide / introduction forms, which overlap with the look of mass SEO.
- **Structure**: first-person "mình" experiment report, summary plus key
  points up front, measured results in tables. Watch the hard line-break
  quirk (one newline is a line break). No cover-thumbnail culture;
  images go inside the body. Create a series from the first post, with
  the "episode 0 = series introduction" form as an option.
- **Tags**: four or five, centred on broad terms such as AI, LLM,
  Machine Learning, Artificial Intelligence and AI Agent, plus one
  specific term.
- **Where to set expectations**: a first post at tens of views, 0–2
  votes and 0 comments is normal, and growth accumulates through search
  over months. Aim for a "usable measured article" that gets bookmarked.
- **The writer chooses at each fork**: wherever the title, spine or
  closing line have several real candidates, the skill stops, presents
  them with a recommendation, and lets the writer pick.

## The honest premise

This is a conversion into the form Viblo readers prefer, nothing more.
Whether a piece gets read depends on the source article's substance
(first-hand experience, real numbers, a claim worth making), which no
conversion can supply. A newborn post normally sits at tens of views
with zero votes and zero comments, and even Editors' Choice pieces have
a median of 15 votes. There is no guarantee of being read.

No referral code goes in (the same decision as for the sibling skills).
Trending is assigned automatically by the system and is not a target;
Editors' Choice is human-curated and not a first-post target.
Reputation does not gate posting.

## Usage

Hand over a Japanese article (file or URL) and ask for the Vietnamese
version. Load SKILL.md as the skill.

## License

MIT
