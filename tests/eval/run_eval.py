#!/usr/bin/env python3
"""LLM evaluation runner (layer 2) for osushi-skills.

For one case file under tests/<skill>/case-NNN.md:

1. Generate: send the skill's SKILL.md as the instruction and the case's
   Input to a chat model, producing a candidate output.
2. Judge: send the Input, the candidate output and the case's rubric
   checklist to the same model and ask for a per-item pass/fail verdict
   as JSON.

The model is served by GitHub Models (free tier). The only credential
needed is the GITHUB_TOKEN environment variable, which GitHub Actions
provides automatically; no extra API keys are required.

The run is report-only: the exit code stays 0 even when rubric items
fail. A non-zero exit means the run itself errored (missing token,
HTTP failure, unparseable judge reply, missing files).

Cases whose Input is longer than --max-input-chars are parsed and
reported, but generation is skipped: the ko/vi cases paste whole
articles as their input, which is beyond what a smoke test should send
to a small free model. Use --dry-run to inspect any case without
calling the API at all (no token needed).

Usage:
    python3 tests/eval/run_eval.py [--case PATH] [--skill PATH]
                                   [--model ID] [--max-input-chars N]
                                   [--dry-run]
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

API_URL = "https://models.github.ai/inference/chat/completions"
API_URL_FALLBACK = "https://models.inference.ai.azure.com/chat/completions"
DEFAULT_MODEL = "openai/gpt-4o-mini"
DEFAULT_CASE = "tests/de-ai-writing/case-001.md"
DEFAULT_MAX_INPUT_CHARS = 2000
PREVIEW_CHARS = 1200

REPO_ROOT = Path(__file__).resolve().parents[2]

SECTION_RE = re.compile(
    r"^##\s+(Input|Reference output|Expected properties / rubric|Notes)\s*$",
    re.MULTILINE,
)
RUBRIC_ITEM_RE = re.compile(r"^- \[ \] (.+)$", re.MULTILINE)
SKILL_NAME_RE = re.compile(r"\*\*対象スキル\*\*[:：]\s*([A-Za-z0-9_-]+)")


def parse_case(text):
    """Split a case file into its named sections.

    Sections are delimited by the case format's own level-2 headings
    (Input / Reference output / Expected properties / rubric / Notes).
    Other level-2 headings inside pasted article text (e.g. the
    Vietnamese headings in the vi case's reference output) do not match
    these names, so they stay inside their section.
    """
    matches = list(SECTION_RE.finditer(text))
    sections = {}
    for i, m in enumerate(matches):
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        sections[m.group(1)] = text[start:end].strip()
    rubric_text = sections.get("Expected properties / rubric", "")
    return {
        "input": sections.get("Input", ""),
        "reference": sections.get("Reference output", ""),
        "rubric": RUBRIC_ITEM_RE.findall(rubric_text),
        "notes": sections.get("Notes", ""),
    }


def resolve_path(raw):
    """Resolve a CLI path: as given, else relative to the repo root."""
    p = Path(raw)
    if p.is_absolute() or p.exists():
        return p
    return REPO_ROOT / p


def build_judge_prompt(case, candidate):
    rubric_lines = "\n".join(
        f"{i}. {item}" for i, item in enumerate(case["rubric"], 1)
    )
    reference = case["reference"] or "(none provided)"
    return f"""You are a strict evaluator. An AI skill was given the original input below and produced the candidate output. Judge the candidate against every rubric item.

## Original input
{case["input"]}

## Candidate output
{candidate}

## Reference output (the author's accepted example; the candidate does not need to match it word for word)
{reference}

## Rubric
{rubric_lines}

Reply with ONLY a JSON object in exactly this shape, no prose around it:
{{"results": [{{"item": 1, "pass": true, "reason": "short reason"}}], "summary": "one or two sentences overall"}}
Include one result per rubric item, in order. Judge only what the rubric asks; do not invent extra criteria."""


def _call_once(url, token, model, messages, temperature):
    body = json.dumps(
        {"model": model, "messages": messages, "temperature": temperature}
    ).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            status = resp.status
            raw = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace") if e.fp else ""
        raise RuntimeError(f"HTTP {e.code}: {raw[:300]}")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        raise RuntimeError(f"non-JSON response (HTTP {status}): {raw[:300]}")
    return data["choices"][0]["message"]["content"]


def chat_completion(token, model, messages, temperature):
    # Primary: models.github.ai with the publisher-prefixed model id.
    # Fallback: the long-standing Azure endpoint, which takes the bare
    # model name (no publisher prefix).
    bare_model = model.split("/", 1)[-1]
    attempts = [
        (API_URL, model),
        (API_URL_FALLBACK, bare_model),
    ]
    errors = []
    for url, mdl in attempts:
        try:
            return _call_once(url, token, mdl, messages, temperature)
        except Exception as e:  # noqa: BLE001 - collect and try next endpoint
            errors.append(f"{url} (model={mdl}): {e}")
    raise RuntimeError("all model endpoints failed: " + " | ".join(errors))


def parse_judge_reply(raw):
    """Parse the judge's JSON reply, tolerating code fences and noise."""
    text = raw.strip()
    if text.startswith("```"):
        text = re.sub(r"^```[a-zA-Z]*\n?", "", text)
        text = re.sub(r"\n?```$", "", text).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start == -1 or end <= start:
            raise
        return json.loads(text[start : end + 1])


def preview(text, limit=PREVIEW_CHARS):
    if len(text) <= limit:
        return text
    return text[:limit] + f"\n... [{len(text)} chars total, truncated]"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--case", default=DEFAULT_CASE, help="case file path")
    ap.add_argument(
        "--skill",
        default=None,
        help="SKILL.md path (default: the case's skill folder)",
    )
    ap.add_argument("--model", default=DEFAULT_MODEL, help="GitHub Models model id")
    ap.add_argument(
        "--max-input-chars",
        type=int,
        default=DEFAULT_MAX_INPUT_CHARS,
        help="skip generation when the case Input is longer than this",
    )
    ap.add_argument(
        "--dry-run",
        action="store_true",
        help="parse and print the requests without calling the API",
    )
    args = ap.parse_args(argv)

    case_path = resolve_path(args.case)
    if not case_path.exists():
        print(f"error: case file not found: {args.case}", file=sys.stderr)
        return 2
    case_text = case_path.read_text(encoding="utf-8")
    case = parse_case(case_text)

    m = SKILL_NAME_RE.search(case_text)
    skill_name = m.group(1) if m else case_path.parent.name
    skill_path = (
        resolve_path(args.skill)
        if args.skill
        else REPO_ROOT / skill_name / "SKILL.md"
    )
    if not skill_path.exists():
        print(f"error: skill file not found: {skill_path}", file=sys.stderr)
        return 2
    skill_text = skill_path.read_text(encoding="utf-8")

    if not case["input"]:
        print("error: no '## Input' section found in the case file", file=sys.stderr)
        return 2
    if not case["rubric"]:
        print(
            "error: no rubric items ('- [ ] ...') found under "
            "'## Expected properties / rubric'",
            file=sys.stderr,
        )
        return 2

    print(f"Case:  {case_path}")
    print(f"Skill: {skill_path}")
    print(f"Model: {args.model}")
    print(f"Input: {len(case['input'])} chars")
    if case["reference"]:
        print(f"Reference output: present ({len(case['reference'])} chars)")
    else:
        print("Reference output: none")
    print(f"Rubric items: {len(case['rubric'])}")
    for i, item in enumerate(case["rubric"], 1):
        print(f"  {i}. {item}")

    too_long = len(case["input"]) > args.max_input_chars
    if too_long:
        print(
            f"Note: Input is {len(case['input'])} chars, over the "
            f"{args.max_input_chars}-char smoke-test limit. Generation "
            "would be skipped for this case (whole-article input)."
        )

    generate_messages = [
        {"role": "system", "content": skill_text},
        {"role": "user", "content": case["input"]},
    ]

    if args.dry_run:
        print("\n--- Generate request (dry run, not sent) ---")
        print(f"POST {API_URL}")
        print(f"model: {args.model}")
        print(f"[system: SKILL.md, {len(skill_text)} chars]")
        print(preview(skill_text))
        print(f"[user: case Input, {len(case['input'])} chars]")
        print(preview(case["input"]))
        print("\n--- Judge request (dry run, not sent) ---")
        print(
            preview(
                build_judge_prompt(case, "<candidate output will be inserted here>")
            )
        )
        return 0

    if too_long:
        print("Skipping generation for this case. Nothing was sent to the API.")
        return 0

    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print(
            "error: GITHUB_TOKEN is not set. In GitHub Actions it is "
            "provided automatically; locally, export a token with access "
            "to GitHub Models, or use --dry-run.",
            file=sys.stderr,
        )
        return 2

    try:
        candidate = chat_completion(token, args.model, generate_messages, 0.2)
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:500]
        print(f"error: generate call failed: HTTP {e.code}: {detail}", file=sys.stderr)
        return 2
    except (urllib.error.URLError, KeyError, IndexError, json.JSONDecodeError) as e:
        print(f"error: generate call failed: {e}", file=sys.stderr)
        return 2

    print("\n--- Candidate output ---")
    print(candidate)

    judge_messages = [
        {
            "role": "system",
            "content": "You are a strict evaluator. Reply with JSON only.",
        },
        {"role": "user", "content": build_judge_prompt(case, candidate)},
    ]
    try:
        raw_reply = chat_completion(token, args.model, judge_messages, 0)
        verdict = parse_judge_reply(raw_reply)
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:500]
        print(f"error: judge call failed: HTTP {e.code}: {detail}", file=sys.stderr)
        return 2
    except (urllib.error.URLError, KeyError, IndexError, json.JSONDecodeError) as e:
        print(f"error: judge call failed: {e}", file=sys.stderr)
        return 2

    results = verdict.get("results")
    if not isinstance(results, list) or not results:
        print("error: judge reply contained no results list", file=sys.stderr)
        return 2

    print("\n--- Rubric results ---")
    passed = 0
    for i, item in enumerate(case["rubric"], 1):
        entry = next(
            (r for r in results if isinstance(r, dict) and r.get("item") == i),
            results[i - 1] if i - 1 < len(results) else {},
        )
        ok = bool(entry.get("pass"))
        passed += ok
        mark = "PASS" if ok else "FAIL"
        reason = entry.get("reason", "(no reason given)")
        print(f"[{mark}] {i}. {item}")
        print(f"       {reason}")
    if verdict.get("summary"):
        print(f"\nSummary: {verdict['summary']}")
    print(f"SCORE: {passed}/{len(case['rubric'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
