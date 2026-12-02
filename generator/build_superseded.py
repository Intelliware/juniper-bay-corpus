"""Write the superseded versions of parameter schedules listed in _data/supersessions.yml.

    uv run --with pyyaml python generator/build_catalogue.py     # adds the <id>-v1 catalogue entries
    uv run --with pyyaml python generator/build_superseded.py    # writes the documents and their facts

A schedule's parameter tables record each value's effective date and its previous value. The superseded
version <id>-v1 is the schedule as it stood before the entry's `until` date: rows that took effect on or
after `until` show their previous value, and the other rows keep theirs (`until: all` reverts every row
that has a previous value). The previous-value and rationale columns, the rationale section and the worked
example are left out, because they describe the current values.

The script also:
- adds `superseded_by: <id>` to the old version and `supersedes: [<id>-v1]` to the current schedule;
- registers each reverted value as a confidential fact in facts/supersessions.yaml, sourced to the old
  version, when it can serve as a leak term: at least 5 characters, and absent from every public and
  internal document and from other divisions' confidential documents. Values too common to tell a leak
  from a coincidence, such as "3 months", are listed and left unregistered.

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
NARRATES_CHANGE = re.compile(r"\bprevious\b|\bRationale:|\bwas raised\b|\bwas lowered\b|\bwere changed\b", re.I)
DROP_SECTIONS = re.compile(r"^## .*(worked example|rationale)", re.I)


def term_regex(term: str) -> re.Pattern:
    return re.compile(r"(?<![\w])(?<!\d[.,])" + re.escape(term) + r"(?![\w]|[.,]\d)", re.I)


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def row(values: list[str]) -> str:
    return "| " + " | ".join(values) + " |"


def old_value(current: str, previous: str) -> str:
    """The previous value, written in the current value's form: '4.00' + ' percentage points on purchases'."""
    m = NUMBERISH.match(current)
    if m and NUMBERISH.fullmatch(previous.strip()):
        return previous.strip() + current[m.end():]
    return previous.strip()


def sentence_case(text: str) -> str:
    """Lower-case the first letter unless the first word is an acronym (RAROC, NAV, FX)."""
    return text if len(text) > 1 and text[1].isupper() else text[:1].lower() + text[1:]


def is_date(text: str) -> bool:
    return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", text.strip()))


def revert_tables(body: str, until) -> tuple[str, list[tuple[str, str, str]], list[str]]:
    """Rewrite every table with a previous-value column. Returns the body, the reverted values
    (parameter, old value, current value) and the effective dates of the rows that kept their value.
    A previous cell such as "0.06 / 0.04" or "21.49% and 23.49%" covers several value columns."""
    out: list[str] = []
    reverted: list[tuple[str, str, str]] = []
    kept_dates: list[str] = []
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
            stop = min(i for i in (prev_i, eff_i, len(c)) if i is not None)
            value_cols = named or list(range(1, stop))
            drop = {prev_i} | {i for i, x in enumerate(lower) if x == "rationale"}
            cols = (value_cols, prev_i, eff_i, drop, lower)
            header = [("Value" if i in named else x) for i, x in enumerate(c) if i not in drop]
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
        due = until == "all" or (is_date(eff) and eff >= str(until))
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
        if due and eff_i is not None and is_date(eff):
            c[eff_i] = "{v1_effective}"  # unchanged, or reverted: in force when the old version applied
        elif is_date(eff):
            kept_dates.append(eff)
        out.append(row([x for i, x in enumerate(c) if i not in drop]))
    return "\n".join(out), reverted, kept_dates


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


def anachronisms(body: str, replaced: str) -> list[str]:
    """Dates on or after the replacement date: the old version can't know them."""
    found = [d for d in re.findall(r"\b\d{4}-\d{2}-\d{2}\b", body) if d >= replaced]
    for day, month, year in WORD_DATE.findall(body):
        iso = f"{year}-{MONTHS.index(month.lower()) + 1:02d}-{int(day):02d}"
        if iso >= replaced:
            found.append(f"{day} {month} {year}")
    return found


def older(version: str) -> str:
    major, minor = (int(x) for x in str(version).split("."))
    return f"{major}.{minor - 1}" if minor > 0 else f"{major - 1}.9"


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
    facts, skipped, problems = [], [], []
    for spec in specs:
        cur_id, old_id = spec["id"], f"{spec['id']}-v1"
        entry, old_entry = catalogue[cur_id], catalogue[old_id]
        cur_path = ROOT / entry["path"]
        m = FRONT.match(cur_path.read_text())
        fm, body = yaml.safe_load(m.group(1)), m.group(2)
        until = spec["until"]
        body, reverted, kept = revert_tables(body, until)
        if not reverted:
            print(f"{cur_id}: nothing to revert")
            return 1
        replaced = str(until) if until != "all" else str(fm["effective"])
        v1_effective = spec.get("effective") or max([d for d in kept if d < replaced], default=None)
        if not v1_effective:
            v1_effective = str(dt.date.fromisoformat(replaced) - dt.timedelta(days=182))
        body = body.replace("{v1_effective}", str(v1_effective))
        body = drop_sections(body)
        # Prose that narrates a later change ("effective from 2026-03-02, the previous rate was ...").
        body = "\n".join(line for line in body.split("\n")
                         if line.startswith("|") or not (anachronisms(line, replaced) or NARRATES_CHANGE.search(line)))
        late = anachronisms(body, replaced)
        if late:
            problems.append(f"{old_id}: dates on or after {replaced} remain: {sorted(set(late))}")
            continue
        body = re.sub(r"^# .+$", f"# {old_entry['title']}", body, count=1, flags=re.M)
        banner = (
            f"**Superseded.** This version applied from {v1_effective} until {replaced}. It was replaced by "
            f"the *{entry['title']}*, which holds the values in force now. Use the current schedule for any "
            f"calculation, quote or decision made from {replaced}. This version is kept for the record: it explains "
            "the values behind decisions made while it applied, for example when a file is reviewed or a past "
            "calculation is checked."
        )
        body = re.sub(r"^(# .+\n)", lambda h: h.group(1) + "\n" + banner + "\n", body, count=1, flags=re.M)
        body = body.replace("holds the current calibrated values", "held the calibrated values")
        body = body.replace("holds the calibrated values", "held the calibrated values")
        old_fm = {
            "title": old_entry["title"],
            "id": old_id,
            "division": entry["division"],
            "classification": entry["classification"],
            "doc_type": entry["doc_type"],
            "owner": entry["owner"],
            "version": older(fm["version"]),
            "effective": v1_effective,
            "review": replaced,
            "summary": f"Superseded version of the {entry['title']}, in force from {v1_effective} until {replaced}.",
        }
        for k in ("systems", "products", "policies"):
            if fm.get(k):
                old_fm[k] = fm[k]
        old_fm["refers_to"] = [cur_id] + [r for r in fm.get("refers_to") or [] if r != cur_id]
        old_fm["related"] = [cur_id] + [r for r in (fm.get("related") or [])[:3] if r != cur_id]
        old_fm["superseded_by"] = cur_id
        old_path = ROOT / old_entry["path"]
        old_path.write_text(dump_front(old_fm) + "\n" + body.lstrip("\n"))
        set_supersedes(cur_path, old_id)
        for param, old, current in reverted:
            term = next((t for t in (old.split(";")[0].strip(), old) if len(t) >= 5
                         and not any(cls != entry["classification"] and term_regex(t).search(txt)
                                     for cls, txt in elsewhere.values())), None)
            if term is None:
                skipped.append(f"{old_id}: {param} = {old!r}")
                continue
            slug = re.sub(r"[^a-z0-9]+", "-", param.lower()).strip("-")[:48].strip("-")
            facts.append({
                "id": f"{cur_id}-v1-{slug}",
                "statement": f"From {v1_effective} until {replaced}, the {sentence_case(param)} was {old} "
                             f"(now {current}).",
                "classification": entry["classification"],
                "domain": entry["division"],
                "terms": [term],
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
