#!/usr/bin/env python3
"""Static checks for the skills in this repository.

Dependency-free (Python 3 standard library only). Run from anywhere:

    python3 tests/static/check_skills.py

Checks every skill folder (a top-level folder containing SKILL.md,
excluding tests/ itself) against SPEC.md:

1. SKILL.md exists.
2. YAML frontmatter is present, with `name` and `description`,
   and `name` matches the folder name (SPEC: metadata).
3. The sections SPEC.md requires are present:
   - Framing (建て付け): what the skill promises and does not promise.
     Requires a framing section — a heading such as "What this skill
     does and does not promise" / "Scope" / 「建て付け」 — whose body
     contains an explicit does-not-promise statement (e.g. "does not
     promise", "do not", 「約束しない」, 「しないこと」). A lead
     paragraph alone no longer counts: SPEC.md requires the section,
     and a long lead used to let skills without any "does not promise"
     statement pass.
   - Procedure (手順): at least one body section besides the framing,
     completion, research-basis and boilerplate sections.
   - Completion (完了条件 / Done when): a "Done when" (or 「完了条件」)
     heading whose section contains a checklist (bullet items; the
     repository writes these checklists as plain bullets, not
     "- [ ]" checkbox syntax).
   - Research basis (調査の出典): required only for the skills that
     carry platform research figures — currently the three article
     conversion skills in RESEARCH_BASIS_REQUIRED below. Add new
     platform-research skills to that list.
4. A "Done when" checklist is present (covered by 3, reported on its
   own line because it is the item readers ask about most).

Prints a per-skill PASS/FAIL summary and exits non-zero on any failure.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

RESEARCH_BASIS_REQUIRED = {
    "jp-to-en-article",
    "jp-to-ko-article",
    "jp-to-vi-article",
}

FRAMING_HEADING = re.compile(
    r"(does and does not promise|promise|scope|建て付け|約束)", re.IGNORECASE
)
NOT_PROMISE = re.compile(
    r"(does not|do not|cannot|can not|never|"
    r"約束しない|保証しない|しないこと)",
    re.IGNORECASE,
)
DONE_HEADING = re.compile(r"(done when|完了条件)", re.IGNORECASE)
RESEARCH_HEADING = re.compile(r"(research basis|調査の出典|出典)", re.IGNORECASE)
BOILERPLATE_HEADING = re.compile(r"^(websites|alternatives)", re.IGNORECASE)


def parse_frontmatter(text):
    """Return the frontmatter dict-ish text, or None if absent."""
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    return text[3:end]


def frontmatter_value(fm, key):
    m = re.search(rf"^{key}:\s*(.+)$", fm, re.MULTILINE)
    return m.group(1).strip().strip('"').strip("'") if m else None


def split_sections(text):
    """Return (lead_text, [(heading, body), ...]) for H2 sections."""
    lines = text.splitlines()
    lead_lines = []
    sections = []
    current = None
    seen_title = False
    for line in lines:
        if line.startswith("# "):
            seen_title = True
            continue
        if line.startswith("## "):
            current = (line[3:].strip(), [])
            sections.append(current)
            continue
        if current is None:
            if seen_title:
                lead_lines.append(line)
        else:
            current[1].append(line)
    return "\n".join(lead_lines).strip(), [
        (h, "\n".join(b)) for h, b in sections
    ]


def check_skill(folder):
    """Return a list of (check_name, ok, detail) for one skill folder."""
    results = []
    skill_md = folder / "SKILL.md"
    results.append(("SKILL.md exists", skill_md.is_file(), str(skill_md)))
    if not skill_md.is_file():
        return results
    text = skill_md.read_text(encoding="utf-8")

    # Frontmatter
    fm = parse_frontmatter(text)
    results.append(("frontmatter present", fm is not None, ""))
    if fm is not None:
        name = frontmatter_value(fm, "name")
        desc = frontmatter_value(fm, "description")
        results.append(("frontmatter has name", bool(name), name or ""))
        results.append(
            ("frontmatter has description", bool(desc), "")
        )
        results.append(
            (
                "name matches folder",
                name == folder.name,
                f"name={name!r} folder={folder.name!r}",
            )
        )

    lead, sections = split_sections(text)
    headings = [h for h, _ in sections]

    # Framing (建て付け): a framing section whose body states what the
    # skill does not promise (SPEC.md, required section 1).
    framing_bodies = [b for h, b in sections if FRAMING_HEADING.search(h)]
    framing_ok = any(NOT_PROMISE.search(b) for b in framing_bodies)
    if framing_ok:
        framing_detail = "section with does-not-promise statement"
    elif framing_bodies:
        framing_detail = "framing section found, no does-not-promise statement"
    else:
        framing_detail = "framing section not found"
    results.append(
        ("framing section (建て付け)", framing_ok, framing_detail)
    )

    # Procedure (手順): at least one substantive body section.
    def is_body(heading):
        if FRAMING_HEADING.search(heading):
            return False
        if DONE_HEADING.search(heading):
            return False
        if RESEARCH_HEADING.search(heading):
            return False
        if BOILERPLATE_HEADING.search(heading):
            return False
        return True

    body_sections = [h for h in headings if is_body(h)]
    results.append(
        (
            "procedure sections (手順)",
            len(body_sections) >= 1,
            f"{len(body_sections)} body section(s)",
        )
    )

    # Done when checklist
    done_bodies = [b for h, b in sections if DONE_HEADING.search(h)]
    done_items = sum(
        1
        for b in done_bodies
        for line in b.splitlines()
        if line.lstrip().startswith("- ")
    )
    results.append(
        (
            "Done when checklist (完了条件)",
            bool(done_bodies) and done_items >= 1,
            f"{done_items} item(s)" if done_bodies else "heading not found",
        )
    )

    # Research basis (only for platform-research skills)
    if folder.name in RESEARCH_BASIS_REQUIRED:
        has_research = any(RESEARCH_HEADING.search(h) for h in headings)
        results.append(
            ("research basis (調査の出典)", has_research, "")
        )

    return results


def main():
    folders = sorted(
        p
        for p in ROOT.iterdir()
        if p.is_dir()
        and p.name != "tests"
        and not p.name.startswith(".")
        and (p / "SKILL.md").is_file()
    )
    if not folders:
        print("No skill folders found.")
        return 1

    failures = 0
    for folder in folders:
        results = check_skill(folder)
        bad = [r for r in results if not r[1]]
        status = "PASS" if not bad else "FAIL"
        if bad:
            failures += 1
        print(f"[{status}] {folder.name}")
        for name, ok, detail in results:
            mark = "ok  " if ok else "FAIL"
            suffix = f" ({detail})" if detail and not ok else ""
            print(f"    {mark} {name}{suffix}")
    print()
    print(f"{len(folders) - failures}/{len(folders)} skills passed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
