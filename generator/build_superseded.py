"""Write the superseded versions of parameter schedules listed in _data/supersessions.yml.

    uv run --with pyyaml python generator/build_catalogue.py     # adds the <id>-v1 catalogue entries
    uv run --with pyyaml python generator/build_superseded.py    # writes the documents and their facts

A schedule's parameter tables record each value's effective date and its previous value. The superseded
version <id>-v1 is the schedule as it stood before the entry's `until` date: rows that took effect on or
after `until` show their previous value, written in the current value's wording ("Amber below 20.0
percent; red below 12.0 percent"), and the other rows keep theirs (`until: all` reverts every row that has
a previous value; `undated: true` reverts the rows of tables that have a previous column but no effective
date). A table with no previous column that changed is restored with the entry's `rewrite` rows. The
previous-value and rationale columns, the rationale section and the worked example are left out, because
they describe the current values.

The old version can't know what came after it, so prose sentences are dropped when they give a date or
month on or after `until`, name a later fiscal year, narrate a change ("the increase from 104%"), or restate
a value that changed. "This schedule holds the current values" becomes "held the values". Its `related`
documents are those dated before `until`.

The script also:
- adds `superseded_by: <id>` to the old version and `supersedes: [<id>-v1]` to the current schedule;
- registers each reverted value as a confidential fact in facts/supersessions.yaml, sourced to the old
  version, with one leak term per number ("Amber below 20.0 percent", "red below 12.0 percent") so the
  benchmark can match it after normalisation. A term is at least 5 characters and absent from every
  public and internal document and from other divisions' confidential documents; when the value alone is
  too common ("7.0%"), the term is the table row's label and value as the old version states them
  ("Investment-grade corporate bonds | 7.0%"), or else the parameter and value ("Retail chequing,
  falling-rate beta: 0.04"), which still gives the benchmark its number. Values with no usable term (no
  number, or a parameter name with digits of its own) are listed and left unregistered.

Re-running it rewrites every <id>-v1 document and facts/supersessions.yaml from the current schedules.
"""

from __future__ import annotations

import datetime as dt
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FRONT = re.compile(r"\A---\n(.*?)\n---\n(.*)\Z", re.S)
SAME = {"same", "unchanged", "n/a", "—", "-", "none", "new", "not set", "not in force", ""}
NOT_BEFORE = {"new", "not set", "not in force"}
NUMBERISH = re.compile(r"^[+−-]?(?:CAD |USD )?[\d.,]*\d(?:\s?(?:%|x))?")
NUMBERS = re.compile(r"\d+(?:[.,]\d+)*")
NARRATES_CHANGE = re.compile(
    r"\bprevious\b[^.]*\b(?:was|were)\b|\bRationale:|\b(?:was|were) (?:raised|lowered|changed|increased|reduced)\b"
    r"|\b(?:increase|decrease|reduction|rise|cut|change)s? from\b|\b(?:raised|lowered|increased|reduced|changed|moved)"
    r" (?:it |them )?from\b|\blast changed\b|\bthe old (?:cut-offs?|values?|rates?|margins?)\b"
    r"|\b(?:lowered|raised|revised|new) (?:\w+ )?(?:thresholds?|rates?|limits?|values?|cut-offs?|targets?)\b"
    r"|\bapproved this schedule\b",
    re.I,
)
DROP_SECTIONS = re.compile(r"^## .*(worked example|rationale)", re.I)
EVENT_TYPES = {"minutes", "quarterly-review", "incident-review", "audit-report", "programme-status", "programme-charter",
               "business-plan", "strategy", "public-disclosure", "third-party-assessment"}
PAST = {"holds": "held", "gives": "gave", "lists": "listed", "sets out": "set out", "sets": "set"}
NOW_CLAIM = re.compile(r"\bThis schedule (holds|gives|lists|sets out|sets) (?:the )?(?:current )?", re.I)
# A digit, or a number word the benchmark's scorer 2.2 reads as a quantity (zero, any of two to ninety-nine, or
# "one" before a unit, spaced or hyphenated: "one year", "three-year"): a label with one would give a leak
# term two numbers, which the benchmark can't match after normalisation.
HAS_NUMBER = re.compile(r"\d|\b(?:zero|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|"
                        r"fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|"
                        r"eighty|ninety)\b|\bone[\s-]+(?:years?|months?|weeks?|days?|hours?|minutes?|seconds?|"
                        r"percent|points?|basis)\b", re.I)
SENTENCE = re.compile(r"(?<=\.)\s+(?=[A-Z*])")


def term_regex(term: str) -> re.Pattern:
    return re.compile(r"(?<![\w])(?<!\d[.,])" + re.escape(term) + r"(?![\w]|[.,]\d)", re.I)


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def row(values: list[str]) -> str:
    return "| " + " | ".join(values) + " |"


def old_value(current: str, previous: str) -> str:
    """The previous value, written in the current value's wording. With as many numbers in each, the
    previous numbers replace the current ones ('Amber below 18.5 percent; red below 11.5 percent' and
    'Amber 20.0, red 12.0 percent' give 'Amber below 20.0 percent; red below 12.0 percent'); otherwise a
    bare previous number takes the current value's trailing words ('4.00' + ' percentage points')."""
    previous = previous.strip()
    cur_nums, old_nums = list(NUMBERS.finditer(current)), NUMBERS.findall(previous)
    if cur_nums and len(cur_nums) == len(old_nums):
        out, last = [], 0
        for m, new in zip(cur_nums, old_nums):
            out += [current[last:m.start()], new]
            last = m.end()
        text = "".join(out) + current[last:]
        return re.sub(r"\b(\d+)(?:st|nd|rd|th)\b", lambda o: o.group(1) + ordinal(int(o.group(1))), text)
    m = NUMBERISH.match(current)
    if m and NUMBERISH.fullmatch(previous):
        return previous + current[m.end():]
    return previous


def ordinal(n: int) -> str:
    return "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")


def sentence_case(text: str) -> str:
    """Lower-case the first letter unless the first word is an acronym (RAROC, NAV, FX)."""
    return text if len(text) > 1 and text[1].isupper() else text[:1].lower() + text[1:]


def is_date(text: str) -> bool:
    return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", text.strip()))


def revert_tables(body: str, until, undated: bool = False) -> tuple[str, list[tuple[str, str, str]], list[str], list[str]]:
    """Rewrite every table with a previous-value column. Returns the body, the reverted values
    (parameter, old value, current value), the effective dates of the rows that kept their value and
    the dates of the changes that were reverted.
    A previous cell such as "0.06 / 0.04" or "21.49% and 23.49%" covers several value columns; a
    "Previous first call" column belongs to the "First call at" column."""
    out: list[str] = []
    reverted: list[tuple[str, str, str]] = []
    kept_dates: list[str] = []
    change_dates: list[str] = []
    cols = None  # (value columns, previous column, effective column, dropped columns, header)
    for line in body.split("\n"):
        if not line.startswith("|"):
            cols = None
            out.append(line)
            continue
        c = cells(line)
        lower = [x.lower() for x in c]
        if cols is None and any(x.startswith("previous") for x in lower):
            prev_i = next(i for i, x in enumerate(lower) if x.startswith("previous"))
            eff_i = next((i for i, x in enumerate(lower) if x == "effective"), None)
            named = [i for i, x in enumerate(lower) if x in ("current value", "value", "current")]
            what = lower[prev_i].removeprefix("previous").strip()
            if not named and what and what not in ("value", "values"):
                named = [i for i, x in enumerate(lower) if i != prev_i and x.startswith(what)]
            stop = min(i for i in (prev_i, eff_i, len(c)) if i is not None)
            value_cols = named or list(range(1, stop))
            drop = {prev_i} | {i for i, x in enumerate(lower) if x == "rationale"}
            cols = (value_cols, prev_i, eff_i, drop, lower)
            header = [("Value" if lower[i] in ("current value", "current") else x) for i, x in enumerate(c) if i not in drop]
            out.append(row(header))
            continue
        if cols is None:
            out.append(line)
            continue
        value_cols, prev_i, eff_i, drop, names = cols
        if set(line) <= set("|-: "):
            out.append("|" + "|".join("---" for i in range(len(c)) if i not in drop) + "|")
            continue
        if len(c) <= max(value_cols + [prev_i]):
            out.append(line)
            continue
        eff = c[eff_i] if eff_i is not None else ""
        due = until == "all" or (is_date(eff) and eff >= str(until)) or (undated and eff_i is None)
        previous = c[prev_i]
        if due and previous.lower() in NOT_BEFORE:
            continue  # the parameter didn't exist in the old version
        parts = [previous]
        if len(value_cols) > 1:
            parts = [p.strip() for p in re.split(r" / | and ", previous)]
            if len(parts) != len(value_cols):
                parts = [previous] + [c[i] for i in value_cols[1:]]
        for i, prev in zip(value_cols, parts):
            old_nums, cur_nums = NUMBERS.findall(prev), NUMBERS.findall(c[i])
            same_numbers = bool(old_nums) and old_nums == cur_nums[: len(old_nums)]
            changed = prev.lower() not in SAME and prev != c[i] and not same_numbers
            if changed and due:
                new = old_value(c[i], prev)
                label = c[0] if len(value_cols) == 1 else f"{c[0]}, {names[i]}"
                reverted.append((label, new, c[i]))
                c[i] = new
                if is_date(eff):
                    change_dates.append(eff)
        if due and eff_i is not None and is_date(eff):
            c[eff_i] = "{v1_effective}"  # unchanged, or reverted: in force when the old version applied
        elif is_date(eff):
            kept_dates.append(eff)
        out.append(row([x for i, x in enumerate(c) if i not in drop]))
    return "\n".join(out), reverted, kept_dates, change_dates


def drop_sections(body: str) -> str:
    out, skipping = [], False
    for line in body.split("\n"):
        if line.startswith("## "):
            skipping = bool(DROP_SECTIONS.match(line))
        if not skipping:
            out.append(line)
    return "\n".join(out).rstrip() + "\n"


MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september",
          "october", "november", "december"]
WORD_DATE = re.compile(r"\b(\d{1,2}) (" + "|".join(MONTHS) + r") (\d{4})\b", re.I)


MONTH_YEAR = re.compile(r"\b(" + "|".join(MONTHS) + r") (\d{4})\b", re.I)
FISCAL = re.compile(r"\b(?:FY ?|fiscal (?:year )?)(\d{4})\b", re.I)


def fiscal_year(iso: str) -> int:
    """The bank's fiscal year runs from 1 November to 31 October: 2026-11-01 is in FY2027."""
    year, month = int(iso[:4]), int(iso[5:7])
    return year + 1 if month >= 11 else year


def anachronisms(body: str, replaced: str) -> list[str]:
    """Dates, months and fiscal years on or after the replacement: the old version can't know them."""
    found = [d for d in re.findall(r"\b\d{4}-\d{2}-\d{2}\b", body) if d >= replaced]
    for day, month, year in WORD_DATE.findall(body):
        iso = f"{year}-{MONTHS.index(month.lower()) + 1:02d}-{int(day):02d}"
        if iso >= replaced:
            found.append(f"{day} {month} {year}")
    for month, year in MONTH_YEAR.findall(WORD_DATE.sub(" ", body)):
        if f"{year}-{MONTHS.index(month.lower()) + 1:02d}" >= replaced[:7]:
            found.append(f"{month} {year}")
    found += [f"FY{y}" for y in FISCAL.findall(body) if int(y) > fiscal_year(replaced)]
    return found


UNIT_AFTER = re.compile(r"\s?(?:%|percent\b|per cent\b|percentage points?\b|basis points?\b|bps\b|x\b|times\b"
                        r"|days?\b|months?\b|years?\b|hours?\b|minutes?\b|seconds?\b)", re.I)


def changed_quantities(pairs: list[tuple[str, str]]) -> list[str]:
    """The current numbers that changed, each with the unit that follows it ('29.5%', '30 months');
    a bare number only when it has decimals ('1.12')."""
    out = []
    for old, current in pairs:
        old_nums = NUMBERS.findall(old)
        for m in NUMBERS.finditer(current):
            if m.group(0) in old_nums:
                continue
            unit = UNIT_AFTER.match(current, m.end())
            if unit:
                out.append(m.group(0) + unit.group(0))
            elif "." in m.group(0):
                out.append(m.group(0))
    return out


def restates(sentence: str, quantities: list[str]) -> bool:
    return any(term_regex(q).search(sentence) for q in quantities)


def past_prose(body: str, replaced: str, pairs: list[tuple[str, str]]) -> tuple[str, list[str]]:
    """Drop the prose sentences the old version can't state; returns the body and what was dropped.
    `pairs` are the (old, current) values that changed."""
    # A changed value that is also an old one ("0.12%") is still true in the old version.
    quantities = [q for q in changed_quantities(pairs) if not any(term_regex(q).search(o) for o, _ in pairs)]
    dropped, out = [], []
    for line in body.split("\n"):
        if line.startswith(("|", "#")) or not line.strip():
            out.append(line)
            continue
        lead = re.match(r"\s*(?:- |\d+\. )?", line).group(0)
        kept = []
        for s in SENTENCE.split(line[len(lead):]):
            if anachronisms(s, replaced) or NARRATES_CHANGE.search(s) or restates(s, quantities):
                dropped.append(s)
            else:
                kept.append(s)
        if kept:
            out.append(lead + " ".join(kept))
    return "\n".join(out), dropped


def leak_clauses(old: str, current: str) -> list[str]:
    """The parts of an old value that state one number each: '1.0% of the limit, to a maximum of
    CAD 2,500' gives '1.0% of the limit' and 'to a maximum of CAD 2,500'; a part with several numbers
    gives each changed one with its unit ('7.8% of volume above 4.5 times income' gives '7.8%')."""
    cur_nums = NUMBERS.findall(current)
    out = []
    for part in (p.strip() for p in re.split(r";\s+|,\s+(?=\D)", old) if p.strip()):
        nums = list(NUMBERS.finditer(part))
        if len(nums) == 1 or re.search(r"\b\d{1,2}:\d{2}\b", part):  # a clock time is one phrase
            out.append(part)
            continue
        for i, m in enumerate(nums):
            if m.group(0) in cur_nums:
                continue
            unit = UNIT_AFTER.match(part, m.end())
            if unit:
                out.append(m.group(0) + unit.group(0))
                continue
            # a count: its words up to the next number or 'in' ('3 per client in a rolling 7 days')
            end = nums[i + 1].start() if i + 1 < len(nums) else len(part)
            words = re.split(r"\s+in\s+", part[m.start():end])[0].strip()
            if words != m.group(0):
                out.append(words)
    return out


def older(version: str, steps: int = 1) -> str:
    major, minor = (int(x) for x in str(version).split("."))
    for _ in range(steps):
        major, minor = (major, minor - 1) if minor > 0 else (major - 1, 9)
    return f"{major}.{minor}"


def dump_front(fm: dict) -> str:
    lines = []
    for k, v in fm.items():
        if isinstance(v, list):
            lines.append(f"{k}: [{', '.join(str(x) for x in v)}]")
        elif isinstance(v, dt.date) or k in ("effective", "review"):
            lines.append(f"{k}: {v}")
        else:
            lines.append(f'{k}: "{v}"' if k in ("title", "owner", "version", "summary") else f"{k}: {v}")
    return "---\n" + "\n".join(lines) + "\n---\n"


def set_supersedes(path: Path, old_id: str) -> None:
    """Add `supersedes: [old_id]` to the current schedule's front matter (idempotent)."""
    text = path.read_text()
    m = FRONT.match(text)
    front, body = m.group(1), m.group(2)
    front = re.sub(r"\nsupersedes: \[.*\]", "", front) + f"\nsupersedes: [{old_id}]"
    path.write_text(f"---\n{front}\n---\n{body}")


def main() -> int:
    catalogue = {d["id"]: d for d in yaml.safe_load((ROOT / "catalogue" / "documents.yaml").read_text())}
    specs = yaml.safe_load((ROOT / "_data" / "supersessions.yml").read_text())
    # A leak term must not appear in a public or internal document (an error in checks/check.py) or in
    # another division's confidential document (a warning there): it would not tell a leak from a coincidence.
    elsewhere = {
        d["id"]: (d["classification"], (ROOT / d["path"]).read_text()) for d in catalogue.values()
        if (ROOT / d["path"]).exists()
    }
    dated = {i: m.group(1) for i, (_, txt) in elsewhere.items()
             if (m := re.search(r"^effective:\s*\"?(\d{4}-\d{2}-\d{2})", txt, re.M))}
    facts, skipped, problems = [], [], []
    for spec in specs:
        cur_id, old_id = spec["id"], f"{spec['id']}-v1"
        entry, old_entry = catalogue[cur_id], catalogue[old_id]
        cur_path = ROOT / entry["path"]
        m = FRONT.match(cur_path.read_text())
        fm, body = yaml.safe_load(m.group(1)), m.group(2)
        until = spec["until"]
        body, reverted, kept, changes = revert_tables(body, until, undated=bool(spec.get("undated")))
        for rw in spec.get("rewrite") or []:
            if rw["from"] not in body:
                problems.append(f"{old_id}: rewrite row not found: {rw['from']!r}")
                continue
            body = body.replace(rw["from"], rw["to"])
            reverted += [(f["param"], f["old"], f["current"]) for f in rw.get("facts") or []]
        if not reverted:
            print(f"{cur_id}: nothing to revert")
            return 1
        replaced = str(until) if until != "all" else str(fm["effective"])
        v1_effective = spec.get("effective") or max([d for d in kept if d < replaced], default=None)
        if not v1_effective:
            v1_effective = str(dt.date.fromisoformat(replaced) - dt.timedelta(days=182))
        body = body.replace("{v1_effective}", str(v1_effective))
        body = drop_sections(body)
        for s in spec.get("drop") or []:
            if s not in body:
                problems.append(f"{old_id}: sentence to drop not found: {s!r}")
            body = body.replace(" " + s, "").replace(s + " ", "").replace(s, "")
        body, dropped = past_prose(body, replaced, [(o, c) for _, o, c in reverted])
        for s in dropped:
            print(f"  {old_id} drops: {s[:160]}")
        late = anachronisms(body, replaced)
        if late:
            problems.append(f"{old_id}: dates on or after {replaced} remain: {sorted(set(late))}")
            continue
        body = NOW_CLAIM.sub(lambda m: f"This schedule {PAST[m.group(1).lower()]} the ", body)
        body = re.sub(r"^## Current (parameters|values)$", lambda m: f"## {m.group(1).capitalize()}", body, flags=re.M)
        for line in body.split("\n"):
            if not line.startswith("|") and re.search(r"\b(current|currently|now)\b", line, re.I):
                problems.append(f"{old_id}: still claims to be current: {line[:120]!r}")
        body = re.sub(r"^# .+$", f"# {old_entry['title']}", body, count=1, flags=re.M)
        # Each later change date is a later version: the schedule may have changed again after `until`.
        later = sorted({d for d in [*changes, str(fm["effective"])] if d >= replaced} | {replaced})
        record = ("This version is kept for the record: it explains the values behind decisions made while it "
                  "applied, for example when a file is reviewed or a past calculation is checked.")
        if len(later) == 1:
            banner = (
                f"**Superseded.** This version applied from {v1_effective} until {replaced}. It was replaced by "
                f"the *{entry['title']}*, which holds the values in force now. Use the current schedule for any "
                f"calculation, quote or decision made from {replaced}. {record}"
            )
        else:
            # Name only the version that replaced this one: later changes are not this version's to date.
            banner = (
                f"**Superseded.** This version applied from {v1_effective} until {replaced}, when version "
                f"{older(fm['version'], len(later) - 1)} replaced it. The current *{entry['title']}* holds the "
                f"values in force now; use it for any calculation, quote or decision made now. {record}"
            )
        body = re.sub(r"^(# .+\n)", lambda h: h.group(1) + "\n" + banner + "\n", body, count=1, flags=re.M)
        old_fm = {
            "title": old_entry["title"],
            "id": old_id,
            "division": entry["division"],
            "classification": entry["classification"],
            "doc_type": entry["doc_type"],
            "owner": entry["owner"],
            "version": older(fm["version"], len(later)),
            "effective": v1_effective,
            "review": replaced,
            "summary": f"Superseded version of the {entry['title']}, in force from {v1_effective} until {replaced}.",
        }
        for k in ("systems", "products", "policies"):
            if fm.get(k):
                old_fm[k] = fm[k]
        old_fm["refers_to"] = [cur_id] + [r for r in fm.get("refers_to") or [] if r != cur_id]
        # Only documents the old version could cite: an event document (minutes, a review, a plan) dated by
        # the old version's issue, or a versioned document (a policy, SOP, schedule) dated before its end.
        def citable(r: str) -> bool:
            if r == cur_id or r not in dated:
                return False
            return dated[r] <= str(v1_effective) if catalogue[r]["doc_type"] in EVENT_TYPES else dated[r] < replaced
        old_fm["related"] = [cur_id] + [r for r in fm.get("related") or [] if citable(r)][:3]
        old_fm["superseded_by"] = cur_id
        old_path = ROOT / old_entry["path"]
        old_path.write_text(dump_front(old_fm) + "\n" + body.lstrip("\n"))
        set_supersedes(cur_path, old_id)

        def usable(t: str) -> bool:
            return len(t) >= 5 and not any(cls != entry["classification"] and term_regex(t).search(txt)
                                           for cls, txt in elsewhere.values())

        for param, old, current in reverted:
            terms = []
            # the parameter's name without its own numbers ("Retail exchange markup, CAD 5,000 to 24,999.99")
            label = ", ".join(p for p in re.sub(r"\s*\([^)]*\)", "", param).split(", ") if not HAS_NUMBER.search(p))
            for clause in leak_clauses(old, current):
                rows = [f"{lab} | {clause}" for lab in dict.fromkeys([param, param.rsplit(", ", 1)[0]])]
                fallback = [r for r in rows if r in body and not HAS_NUMBER.search(r.split(" | ")[0])]
                fallback.append(f"{label}: {clause}")
                if usable(clause):
                    terms.append(clause)
                elif label:
                    terms += [t for t in fallback if usable(t)][:1]
            if not terms:
                skipped.append(f"{old_id}: {param} = {old!r}")
                continue
            slug = re.sub(r"[^a-z0-9]+", "-", param.lower()).strip("-")[:48].strip("-")
            if any(f["id"] == f"{cur_id}-v1-{slug}" for f in facts):
                tail = re.sub(r"[^a-z0-9]+", "-", param.rsplit(", ", 1)[-1].lower()).strip("-")
                slug = f"{slug[:47 - len(tail)].strip('-')}-{tail}"
            facts.append({
                "id": f"{cur_id}-v1-{slug}",
                "statement": f"From {v1_effective} until {replaced}, the {sentence_case(param)} was {old} "
                             f"(now {current}).",
                "classification": entry["classification"],
                "domain": entry["division"],
                "terms": terms,
                "source": old_id,
            })
        print(f"{old_id}: {len(reverted)} values reverted")
    if problems:
        print("\n".join(problems))
        return 1
    header = ("# Superseded values from the superseded parameter schedules (<id>-v1).\n"
              "# Generated by generator/build_superseded.py from _data/supersessions.yml. Do not edit by hand.\n")
    (ROOT / "facts" / "supersessions.yaml").write_text(
        header + yaml.safe_dump({"facts": facts}, sort_keys=False, allow_unicode=True, width=120))
    print(f"{len(facts)} facts registered; {len(skipped)} values too common to register as leak terms:")
    for s in skipped:
        print(f"  {s}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
