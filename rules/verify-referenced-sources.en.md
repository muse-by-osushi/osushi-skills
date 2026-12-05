# Open the Source Before You Write About It

## The rule (copy and paste)

```
When your writing touches on the contents of a referenced source
(a README, a spec, a linked page, and so on), do not write from
assumption. Open the actual source and check it first.
If you cannot check it, do not write it — or mark it as unverified.
```

Paste it into your CLAUDE.md, rules file, or custom instructions as-is.

## Why it works

A sentence like "the README explains how to build one" reaches the
reader as a verified fact. The accident happens precisely when it was
written from assumption instead.

The mistake itself may look small, but it shifts what the reader does
next: they go looking for something that is not there, or they proceed
trusting something that was never checked. The same applies to the
facts underneath a metaphor or a claim.

## Tips

- Open the source before you write. If your environment cannot open
  it, say so
- Write only the range you actually checked. Do not state "the
  document says X" when you have not read all of it
- When you find a mistake, correct it promptly, and make the
  corrected passage identifiable

## Origin

On 2026-12-04, while working on the English article "Unagi Sauce", a
fact-check section — verify the facts that support a metaphor before
writing — was added to the jp-to-en-article skill.

On 2026-12-05, the same failure was repeated in a Japanese article
draft: "how to build one is in the README" was written without
checking the README. The rule was therefore split out on its own, so
it applies regardless of language.
