# jp-to-en-article

A skill that rebuilds a Japanese article as an English article, instead
of translating it.

Japanese articles often run claim, evidence, personal story. Translated
as-is, that order reads awkwardly in English. The English pieces that
travel run the other way: a first-person scene first, a stated position,
then the evidence. This skill rebuilds the piece in that order and
register.

## What is inside

- **Title first**: short and abstract-leaning, with the topic keywords
  kept. Articles and plurals set the scope of the claim, and the
  concrete detail moves to the subtitle.
- **Inverted structure**: first-person scene or confession (lines 1 to
  3), then the claim, then the evidence. One spine contrast, standing
  on its own.
- **Register**: paragraphs of one to three sentences, aphorisms on their
  own lines, headings named after scenes, and an ending that is an
  imperative, a question or an aphorism.
- **A unique position, stated early**: the first-hand ground nobody else
  can write from, plus the timeframe for experiment reports.
- **A visible series thread**: one closing line that names the theme.
- **The writer chooses at each fork**: wherever the title, subtitle,
  spine, aphorisms or closing line have several real candidates, the
  skill stops, presents them, and lets the writer pick.

## The honest premise

This is a conversion into the form English-speaking readers prefer,
nothing more. Whether a piece gets read depends on the source article's
substance (first-hand experience, real numbers, a claim worth making),
which no conversion can supply. There is no guarantee of being read.
The conversion improves the fit; the material does the rest.

## Usage

Hand over a Japanese article (file or URL) and ask for the English
rebuild. Load SKILL.md as the skill. The title pattern list lives in
references/title-patterns.md.

## Worked examples

- Discovery essay: a faithful translation, "Discovery Dies in a
  Sandbox", rebuilt as "AI Discoveries Die in a Sandbox" (confession
  opening, inverted order).
- Hospital phone essay: "The Clinic Struggles With Its Calls" (the
  setting compressed to one word, clinic; the register kept at
  struggle).
- praise-craft essay: "AI Interviewers Need Manners" (the title process
  itself is the worked example: abstract draft, keywords restored,
  subject moved to the AI side, bare plural for a general claim).

## License

MIT
