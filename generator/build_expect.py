"""Propose `expect` blocks for questions that don't have one yet.

    uv run --with pyyaml python generator/build_expect.py            # write proposals into questions/*.yaml
    uv run --with pyyaml python generator/build_expect.py --dry-run  # print them instead

For every question with no `expect` block, it:
- sets `kind: lookup` when the question has no kind;
- generates `expect.values` from every number in the answer, digits or words ("three"; "one" only
  before a unit; ordinals and fractions aren't numbers), with its unit, as the benchmark's scorer
  (version 2.2) reads units (CAD, USD, %, pp, bps, points, business days, calendar days, days, weeks,
  months, years, hours, minutes, seconds, or none for a count or a unit the scorer doesn't read);
- gives calculations a relative tolerance of 0.001.

The proposal is a starting point, not the answer key. Review every question by hand afterwards:
drop numbers the question doesn't ask for (figures restated from the question, comparisons, context),
add `phrases` wherever a key fact isn't a number, and set `fictional: true` where the expected values
are Juniper Bay's own figures rather than public regulatory or industry values. Questions that already
have an `expect` block are never changed, so reviewed blocks survive a re-run.

The block shapes are in using-with-opencg.md; checks/check.py checks them.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CALC_TOLERANCE = 0.001

SCALES = {"hundred": 1e2, "thousand": 1e3, "k": 1e3, "million": 1e6, "mn": 1e6, "mm": 1e6, "m": 1e6,
          "billion": 1e9, "bn": 1e9}
# (pattern after the number, unit) in the order the benchmark's scorer (version 2.2) tries them.
UNITS = [
    (r"percentage\s+points?|pp\b", "pp"),
    (r"basis\s+points?|bps\b|bp\b", "bps"),
    (r"points?\b|pts?\b", "points"),  # a count or score, never percentage points
    (r"%|per\s*cent\b|percent\b", "%"),
    # "second" only as a unit, never "second-line"; a bare "s" is read separately (bare_seconds)
    (r"seconds\b|second\b(?!-[a-z])|secs?\b", "seconds"),
    # business, banking, trading and working days are one unit, calendar days another; a plain "days"
    # matches either
    (r"(?:business|banking|trading|working)[\s-]+days?\b", "business days"),
    (r"calendar[\s-]+days?\b", "calendar days"),
    (r"days?\b", "days"),
    (r"weeks?\b", "weeks"),
    (r"months?\b", "months"),
    (r"years?\b", "years"),
    (r"hours?\b", "hours"),
    (r"minutes?\b", "minutes"),
    (r"CAD\b", "CAD"),
    (r"USD\b", "USD"),
]
ONES = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9}
TEENS = {"ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16,
         "seventeen": 17, "eighteen": 18, "nineteen": 19}
TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}
WORDS = {"zero": 0, **ONES, **TEENS, **TENS}
_TENS_ALT, _ONES_ALT = "|".join(TENS), "|".join(ONES)
# An ordinal or fraction after a hyphen makes the word part of it ("twenty-first", "two-thirds"): not a number.
_ORDINAL = (r"(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|halves|half"
            r"|thirds?|quarters?|fourths?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?)")
# Number words count anywhere, zero to ninety-nine with compounds ("twenty-four"), but never as the tail of a
# hyphenated word ("one-fifty"), in "twenty-twenty", or as part of an ordinal or fraction; "one" counts only
# before a unit or scale word, since in prose it is almost always a pronoun ("one of the").
WORD_NUM = (r"\b(?<![a-z]-)(?:"
            r"(?:" + _TENS_ALT + r")(?:-(?:" + _ONES_ALT + r")\b|\x20(?:" + _ONES_ALT + r")\b(?!-[a-z]))?"
            r"(?!-(?:" + _TENS_ALT + r")\b)"
            r"|zero|" + "|".join(TEENS) + r"|" + _ONES_ALT + r")\b"
            r"(?!-" + _ORDINAL + r"\b)")
MONTHS = (
    "january|february|march|april|may|june|july|august|september|october|november|december|"
    "jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec"
)
NOISE = [
    re.compile(r"\b\d{4}-\d{2}(?:-\d{2})?\b"),  # ISO dates and months
    re.compile(r"\b\d{1,2}/\d{1,2}/\d{2,4}\b"),
    re.compile(rf"\b\d{{1,2}}\s+(?:{MONTHS})\.?,?\s+\d{{4}}\b", re.I),
    re.compile(rf"\b(?:{MONTHS})\.?\s+\d{{1,2}},?\s+\d{{4}}\b", re.I),
    re.compile(rf"\b\d{{1,2}}\s+(?:{MONTHS})\b", re.I),
    re.compile(rf"\b(?:{MONTHS})\.?\s+\d{{4}}\b", re.I),
    re.compile(r"\b(?:Q[1-4]|H[12]|FY)\s?'?\d{2,4}\b", re.I),
    re.compile(r"\b\d{1,2}:\d{2}\b"),  # clock times: state them as phrases
    re.compile(r"(?m)^\s*\d{1,2}[.)]\s"),
]
NUMBER = re.compile(
    r"(?:(?P<pre>\bCAD|\bC\$|\bUS\$|\bUSD|\$)\s?)?"
    r"(?P<num>\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?|\.\d+|" + WORD_NUM + r")"
    r"(?:\s?(?P<scale>hundred|thousand|million|billion|mn|mm|bn|k|m)\b)?"
    r"(?=(?P<rest>[^\n]{0,24}))",
    re.I,
)
_WORD_BEFORE = re.compile(r"\b(?:" + "|".join(WORDS) + r")\s+$", re.I)


def word_value(raw: str) -> int | None:
    """The value of a number word or compound ("seven", "twenty-four"); None for digits."""
    parts = re.split(r"[-\s]+", raw.lower())
    return sum(WORDS[p] for p in parts) if all(p in WORDS for p in parts) else None


def unit_after(rest: str) -> str | None:
    rest = rest.lstrip()
    if rest.startswith("-") and rest[1:2].isalpha():  # "2-day", "two-business-day"
        rest = rest[1:]
    for pattern, name in UNITS:
        if re.match(pattern, rest, re.I):
            return name
    return None


def bare_seconds(m: re.Match) -> bool:
    """A lowercase "s" after a number is seconds ("11 s", "5s"), never an uppercase initial ("10 S. Main"),
    nor a plural: "s" attached to a number ending in 0 ("the 30s", "HTTP 500s", "1990s") or after a number
    word ("five 9s")."""
    raw, rest = m.group("num"), m.group("rest") or ""
    hit = re.match(r"( ?)s(?:(?=\.(?:\s|$))|(?![\w&/'.]))", rest)
    if not hit or word_value(raw) is not None:
        return False
    if hit.group(1) == "":
        if raw.replace(",", "").split(".")[0].endswith("0"):
            return False
        if _WORD_BEFORE.search(m.string[: m.start()]):
            return False
    return True


def answer_values(text: str) -> list[dict]:
    """Every number the answer states, as {value, unit}, in order, without duplicates, read as the
    benchmark's scorer 2.2 reads it (dates, clock times and list markers aside)."""
    for rx in NOISE:
        text = rx.sub(" ", text)
    out: list[dict] = []
    for m in NUMBER.finditer(text):
        words = word_value(m.group("num"))
        raw = str(words) if words is not None else m.group("num").replace(",", "")
        scale_word = (m.group("scale") or "").lower()
        scale = SCALES.get(scale_word, 1.0)
        rest = m.group("rest") or ""
        unit = unit_after(rest)
        if unit is None and not scale_word and bare_seconds(m):
            unit = "seconds"
        if words == 1 and unit == "points" and re.match(r"\s*point\b", rest, re.I):
            unit = None  # "at one point", "one point of contact"
        if words == 1 and not (unit or scale_word):
            continue  # "one" is a pronoun unless a unit or scale word follows
        pre = (m.group("pre") or "").upper()
        if unit in ("CAD", "USD"):
            pre, unit = (unit if pre in ("", "$") else pre), None
        if pre in ("CAD", "C$", "$"):
            unit = "CAD"
        elif pre in ("USD", "US$"):
            unit = "USD"
        value = float(raw) * scale
        if unit is None and not scale_word and "." not in raw and "," not in m.group("num") and 1900 <= value <= 2100:
            continue  # a year
        if value == int(value) and not ("." in raw and scale == 1.0):
            value = int(value)
        else:
            value = round(value, 10)
        item = {"value": value, "unit": unit} if unit else {"value": value}
        if item not in out:
            out.append(item)
    return out


def scalar(v) -> str:
    """A YAML flow scalar: plain when safe, double-quoted (JSON) otherwise."""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int | float):
        return repr(v)
    s = str(v)
    if re.fullmatch(r"[A-Za-z][A-Za-z0-9 _-]*", s) and s.lower() not in {"yes", "no", "on", "off", "null", "true", "false"}:
        return s
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def flow(d: dict) -> str:
    return "{" + ", ".join(f"{k}: {scalar(v)}" for k, v in d.items()) + "}"


def render_expect(expect: dict, indent: str = "  ") -> list[str]:
    """The `expect` block in the corpus's house style: one flow mapping per item."""
    lines = [f"{indent}expect:"]
    for key in ("abstain",):
        if key in expect:
            lines.append(f"{indent}  {key}: {scalar(expect[key])}")
    for key in ("values", "superseded_values"):
        if expect.get(key):
            lines.append(f"{indent}  {key}:")
            lines += [f"{indent}    - {flow(v)}" for v in expect[key]]
    for key in ("phrases", "superseded_phrases"):
        if expect.get(key):
            lines.append(f"{indent}  {key}:")
            for p in expect[key]:
                flag = f", discloses: {scalar(p['discloses'])}" if "discloses" in p else ""
                lines.append(f"{indent}    - {{any_of: [{', '.join(_q(s) for s in p['any_of'])}]{flag}}}")
    if "absent_terms" in expect:
        lines.append(f"{indent}  absent_terms: [{', '.join(_q(s) for s in expect['absent_terms'])}]")
    if "tolerance" in expect:
        lines.append(f"{indent}  tolerance: {scalar(expect['tolerance'])}")
    return lines


def _q(s: str) -> str:
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


def blocks(text: str) -> list[tuple[int, int]]:
    """(start, end) line ranges of each `- id:` item in a question file."""
    lines = text.split("\n")
    starts = [i for i, line in enumerate(lines) if line.startswith("- id:")]
    ends = starts[1:] + [len(lines)]
    out = []
    for s, e in zip(starts, ends, strict=True):
        while e > s + 1 and not lines[e - 1].strip():
            e -= 1
        out.append((s, e))
    return out


def propose(q: dict) -> dict:
    expect: dict = {"values": answer_values(str(q.get("answer", "")))}
    if q.get("kind") == "calculation":
        expect["tolerance"] = CALC_TOLERANCE
    return expect


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    changed = 0
    for path in sorted((ROOT / "questions").glob("*.yaml")):
        text = path.read_text()
        items = yaml.safe_load(text) or []
        lines = text.split("\n")
        ranges = blocks(text)
        assert len(ranges) == len(items), path
        for (start, end), q in reversed(list(zip(ranges, items, strict=True))):
            if "expect" in q or q.get("kind") == "unanswerable":
                continue
            expect = propose(q)
            if args.dry_run:
                print(f"{q['id']}: {q['answer']}\n  -> {expect}")
                continue
            lines[end:end] = render_expect(expect)
            if not q.get("kind"):
                lines.insert(start + 1, "  kind: lookup")
            changed += 1
        if not args.dry_run:
            path.write_text("\n".join(lines))
    print(f"{changed} questions given a proposed expect block; review each by hand")
    return 0


if __name__ == "__main__":
    sys.exit(main())
