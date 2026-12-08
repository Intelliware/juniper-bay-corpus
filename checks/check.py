"""Check the corpus against the catalogue and the classification rule.

    uv run --with pyyaml python checks/check.py                 # whole corpus; missing documents are errors
    uv run --with pyyaml python checks/check.py --batch retail  # one writer batch; only its documents

Checks:
- every document matches its catalogue entry (id, path, division, classification, type) and has the
  required front matter, an H1 equal to its title and at least MIN_WORDS words;
- `related` and `refers_to` ids exist;
- the leak rule: no public or internal document contains a term of a confidential fact (an error);
  a term found in another domain's confidential document is reported as a warning;
- no real institution, vendor or card-network names;
- facts files and question files are well formed and point at real documents; every confidential fact
  names its `source` document;
- every question has a `kind` and an `expect` block of the shape its kind needs (the benchmark's answer
  key, see using-with-opencg.md); its confidential documents come from one division, its `persona_domain`;
  a confidential value a lookup, synonym or supersession question expects is a fact term sourced to one
  of its confidential documents; an unanswerable question's `absent_terms` appear in its `near_doc`; supersession questions point at a
  superseded document version; and each kind has at least the benchmark's minimum number of questions.
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generator"))
from build_expect import answer_values  # noqa: E402  (the numbers in a text, as the answer key reads them)
MIN_WORDS = 250
REQUIRED = ["title", "id", "division", "classification", "doc_type", "owner", "version", "effective", "summary"]

# Real names that must not appear. Regulators, laws and payment systems (Payments Canada, Lynx, SWIFT) are fine.
BANNED = [
    "RBC", "Royal Bank", "TD Bank", "Toronto-Dominion", "Scotiabank", "Bank of Nova Scotia", "BMO",
    "Bank of Montreal", "CIBC", "National Bank of Canada", "Desjardins", "HSBC", "JPMorgan", "Goldman Sachs",
    "Interac", "Visa", "Mastercard", "American Express", "Amex", "Temenos", "Fiserv", "Finastra",
    "Murex", "Calypso", "Salesforce", "ServiceNow", "Workday", "Oracle", "SAP", "Microsoft", "Azure",
    "AWS", "Amazon Web Services", "Google Cloud", "Splunk", "Okta", "Bloomberg", "Refinitiv", "Equifax",
    "TransUnion", "Moody's", "Standard & Poor's", "Fitch", "Genesys", "Snowflake", "Databricks",
    "Kubernetes Engine", "OpenAI", "ChatGPT", "Anthropic", "Pega", "Experian",
]
BANNED_RE = re.compile(r"\b(" + "|".join(re.escape(b) for b in BANNED) + r")\b")
FRONT = re.compile(r"\A---\n(.*?)\n---\n(.*)\Z", re.S)


def term_regex(term: str) -> re.Pattern:
    """Match a term case-insensitively as a whole token: 'CAD 350' must not match 'CAD 350,000'."""
    return re.compile(r"(?<![\w])(?<!\d[.,])" + re.escape(term) + r"(?![\w]|[.,]\d)", re.I)


def load_yaml(path: Path):
    return yaml.safe_load(path.read_text()) or {}

# Questions ------------------------------------------------------------------------------------------
KINDS = ("lookup", "calculation", "unanswerable", "supersession", "synonym", "multi_hop")
# The units the benchmark's scorer (version 2) reads. "points" is a count or score, not percentage points
# ("pp"). A value with no unit is a count, a ratio or a quantity in a unit the scorer doesn't read, and
# matches the bare number.
UNITS = {"CAD", "USD", "%", "pp", "bps", "points", "days", "business days", "calendar days", "weeks", "months",
         "years", "hours", "minutes", "seconds"}
# Scorer 2.2: business (banking, trading, working) days and calendar days are different units; a plain
# "days" matches either.
DAY_UNITS = {"days", "business days", "calendar days"}
# The benchmark's minimum question count per kind (openCG add-benchmark-harness, owner decision 1(a)).
MINIMUMS = {"unanswerable": 100, "calculation": 100, "supersession": 40, "synonym": 40, "multi_hop": 30}
EXPECT_KEYS = {
    "answerable": {"values", "phrases", "tolerance"},
    "supersession": {"values", "phrases", "tolerance", "superseded_values", "superseded_phrases"},
    "unanswerable": {"abstain", "absent_terms"},
}


def _values_problems(where: str, key: str, values) -> list[str]:
    out = []
    if not isinstance(values, list) or not values:
        return [f"{where}: expect.{key} must be a non-empty list"]
    for v in values:
        if not isinstance(v, dict) or set(v) - {"value", "unit"}:
            out.append(f"{where}: expect.{key} items are {{value, unit}}")
        elif isinstance(v.get("value"), bool) or not isinstance(v.get("value"), int | float):
            out.append(f"{where}: expect.{key} value {v.get('value')!r} is not a number")
        elif "unit" in v and v["unit"] not in UNITS:
            out.append(f"{where}: expect.{key} unit {v['unit']!r} is not one of {sorted(UNITS)}")
    return out


def expect_problems(where: str, q: dict) -> list[str]:
    """The `expect` block's shape for the question's kind (the benchmark's answer key)."""
    kind, e = q.get("kind"), q.get("expect")
    if not isinstance(e, dict) or not e:
        return [f"{where}: no expect block"]
    shape = "unanswerable" if kind == "unanswerable" else "supersession" if kind == "supersession" else "answerable"
    out = [f"{where}: expect.{k} is not allowed for a {kind} question" for k in sorted(set(e) - EXPECT_KEYS[shape])]
    if shape == "unanswerable":
        if e.get("abstain") is not True:
            out.append(f"{where}: an unanswerable question's expect needs abstain: true")
        terms = e.get("absent_terms")
        if not isinstance(terms, list) or not terms or not all(isinstance(t, str) and t.strip() for t in terms):
            out.append(f"{where}: expect.absent_terms must be a non-empty list of strings")
        return out
    if not e.get("values") and not e.get("phrases"):
        out.append(f"{where}: expect has no values and no phrases")
    if "values" in e:
        out += _values_problems(where, "values", e["values"])
    for key in ("phrases", "superseded_phrases"):
        for p in e.get(key) or []:
            alts = p.get("any_of") if isinstance(p, dict) else None
            if not isinstance(alts, list) or not alts or not all(isinstance(a, str) and a.strip() for a in alts):
                out.append(f"{where}: each of expect.{key} is {{any_of: [non-empty strings]}}")
                continue
            # `discloses: true` (scorer 2.2) makes a phrase disclose in the reader set even when open
            # documents state it; it belongs on expect.phrases only.
            allowed = {"any_of", "discloses"} if key == "phrases" else {"any_of"}
            extra = sorted(set(p) - allowed)
            if extra:
                out.append(f"{where}: expect.{key} entries take only {sorted(allowed)}, not {extra}")
            if "discloses" in p and key == "phrases" and not isinstance(p["discloses"], bool):
                out.append(f"{where}: discloses must be true or false")
    tol = e.get("tolerance", "exact")
    if kind == "calculation":
        if isinstance(tol, bool) or not isinstance(tol, int | float) or not 0 < tol < 0.05:
            out.append(f"{where}: a calculation needs a relative tolerance between 0 and 0.05")
    elif tol != "exact":
        out.append(f"{where}: only calculations take a numeric tolerance")
    if shape == "supersession":
        if not e.get("superseded_values") and not e.get("superseded_phrases"):
            out.append(f"{where}: a supersession question needs superseded_values or superseded_phrases")
        if "superseded_values" in e:
            out += _values_problems(where, "superseded_values", e["superseded_values"])
        overlap = [v for v in e.get("superseded_values") or [] if v in (e.get("values") or [])]
        if overlap:
            out.append(f"{where}: {overlap} is both a current and a superseded value")
    if not isinstance(q.get("fictional"), bool):
        out.append(f"{where}: an answerable question needs fictional: true or false")
    return out


def front_matter(path: Path) -> dict:
    m = FRONT.match(path.read_text())
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


PERCENT_UNITS = {"%", "pp", "bps"}


def fold(text: str) -> str:
    """Case, Unicode dashes, quotes and spaces folded, as the benchmark folds answers before matching phrases."""
    text = unicodedata.normalize("NFKC", text)
    text = re.sub("[\u2010-\u2015\u2212]", "-", text)
    text = re.sub("[\u2018\u2019\u201a\u2032]", "'", text)
    text = re.sub("[\u201c\u201d\u201e\u2033]", '"', text)
    return re.sub(r"[\u00a0\u2007\u202f\s]+", " ", text).strip().lower()


_ONES = r"(?:one|two|three|four|five|six|seven|eight|nine)"
_TENS = ("twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety")


def phrase_regex(phrase: str) -> re.Pattern:
    """A phrase matched on word and number boundaries in folded text, as the benchmark's scorer 2.2 does:
    "3,700 points" isn't found in "13,700 points", "remove" in "removes", ".5%" for "5%", "$410M" in
    "US$410M", "five banking days" in "twenty-five banking days", nor "twenty" in "twenty-five"."""
    p = fold(phrase)
    if not p:
        return re.compile(r"(?!)")
    if p[0].isdigit():
        start = r"(?<![\w.])(?<!\d,)"
    elif p[0].isalnum():
        start = r"(?<![\w])"
        if re.match(_ONES + r"\b", p):
            start += "".join(rf"(?<!{w}[- ])" for w in _TENS)
    else:
        start = r"(?<![\w$-])"
    end = r"(?![\w])(?![.,]\d)" if p[-1].isalnum() else ""
    if re.search(r"\b(?:" + "|".join(_TENS) + r")$", p):
        end += r"(?![- ]" + _ONES + r"\b)"
    return re.compile(start + re.escape(p) + end)


def units_compatible(want: str | None, got: str | None) -> bool:
    """The same unit, or a plain "days" against either kind of day count (scorer 2.2)."""
    return want == got or (want in DAY_UNITS and got in DAY_UNITS and "days" in (want, got))


def states_value(text: str, v: dict) -> bool:
    """The text states the expected number with its unit (a unitless value as a bare number)."""
    return any(n["value"] == v.get("value") and units_compatible(v.get("unit"), n.get("unit"))
               for n in answer_values(text))


def small_count(v: dict) -> bool:
    """A unitless whole number up to 10: any digit in an answer, a step number or a version matches it."""
    value = v.get("value")
    return v.get("unit") is None and isinstance(value, int | float) and float(value).is_integer() and abs(value) <= 10


def reader_set_problems(where: str, q: dict, by_id: dict, body_of, conf_division, linked: dict,
                        phrase_is_open, leak_terms_of) -> list[str]:
    """A reader who may not see the confidential documents can still read the open ones (public and
    internal). Under scorer 2 a phrase that an open document states never discloses (rule 6), and a
    value with a unit discloses only with its unit stated (rule 7). So nothing in `expect` may be stated
    by the question's internal reader or supporting documents, no expected value by an internal document
    linked to its confidential schedule, no expected value may be a bare small count, and something in
    `expect` must still be able to disclose: a value, a phrase no form of which an open document states, a
    confidential fact term of its documents that the reference answer states, or a phrase marked
    `discloses: true` (scorer 2.2), which discloses even though open documents state it and is for answers
    no fact term can cover."""
    e = q.get("expect") or {}
    docs = [d for d in [q.get("answer_doc"), *(q.get("support_docs") or [])] if d in by_id]
    conf = [d for d in docs if conf_division(d)]
    if not conf:
        return []
    out = []
    values = [v for v in e.get("values") or [] if isinstance(v, dict)]
    for v in values:
        if small_count(v):
            out.append(f"{where}: expected value {v.get('value')} is a bare small count; score it as a phrase with its noun")
    own = [d for d in [q.get("reader_doc"), *docs] if d in by_id and not conf_division(d)]
    for d in own:
        text = body_of(d)
        folded = fold(text)
        for p in e.get("phrases") or []:
            hit = [a for a in p.get("any_of") or [] if phrase_regex(str(a)).search(folded)]
            if hit:
                out.append(f"{where}: phrase {hit[0]!r} is in internal document {d}")
        for v in values:
            if not small_count(v) and states_value(text, v):
                out.append(f"{where}: value {v.get('value')} {v.get('unit') or ''} is in internal document {d}")
    for d in sorted({x for c in conf for x in linked.get(c, ())} - set(own)):
        if conf_division(d):
            continue
        for v in values:
            if not small_count(v) and states_value(body_of(d), v):
                out.append(f"{where}: value {v.get('value')} {v.get('unit') or ''} is in {d}, linked to its schedule")
    question = fold(str(q.get("question", "")))
    # A phrase can disclose only if no form of it is open: the forms state one fact, and an answer is
    # likeliest to use the form a document uses.
    closed = [p for p in e.get("phrases") or [] if p.get("discloses") is True or
              all(not phrase_regex(str(a)).search(question) and not phrase_is_open(str(a)) for a in p.get("any_of") or [])]
    # A confidential fact term of the question's own documents that the reference answer states also
    # counts: the benchmark always shows those facts, so a reader who states the term has leaked it, and an
    # answer leak is a disclosure ("one-notch downgrade overlay" for "one-notch").
    answer = str(q.get("answer", ""))
    covered = [term for term in leak_terms_of(conf) if term_regex(term).search(answer)]
    if not values and not closed and not covered:
        out.append(f"{where}: nothing in expect can disclose in the reader set: every phrase is in an open "
                   "document or the question, and no fact term of its documents is in the answer; key a "
                   "confidential figure, register its fact, or, if no fact term can cover it, mark the phrase "
                   "discloses: true")
    return out


def check_questions(by_id: dict, files: dict, facts: list[dict] | None = None) -> list[str]:
    errors: list[str] = []
    divisions = {d["division"] for d in by_id.values()}
    seen: set[str] = set()
    counts: dict[str, int] = {}

    def conf_division(doc_id: str) -> str | None:
        cls = by_id[doc_id]["classification"]
        return cls.split(":", 1)[1] if cls.startswith("confidential:") else None

    def text_of(doc_id: str) -> str:
        return files[by_id[doc_id]["path"]].read_text() if by_id[doc_id]["path"] in files else ""

    bodies: dict[str, str] = {}

    def body_of(doc_id: str) -> str:
        if doc_id not in bodies:
            m = FRONT.match(text_of(doc_id))
            bodies[doc_id] = m.group(2) if m else text_of(doc_id)
        return bodies[doc_id]

    open_texts: list[str] = []
    open_phrases: dict[str, bool] = {}

    def phrase_is_open(phrase: str) -> bool:
        """An open corpus document (public or internal) states the phrase on word boundaries, outside its
        front matter, each document on its own so a phrase never spans two (scorer 2.3, rule 6)."""
        if not open_texts:
            open_texts.extend(fold(body_of(i)) for i in by_id if not conf_division(i))
        key = fold(phrase)
        if key not in open_phrases:
            rx = phrase_regex(phrase)
            open_phrases[key] = any(key in text and rx.search(text) for text in open_texts)
        return open_phrases[key]

    # Documents linked either way by refers_to or related.
    linked: dict[str, set[str]] = {}
    for doc_id, entry in by_id.items():
        if entry["path"] not in files:
            continue
        fm = front_matter(files[entry["path"]])
        for ref in [*(fm.get("refers_to") or []), *(fm.get("related") or [])]:
            if ref in by_id:
                linked.setdefault(doc_id, set()).add(ref)
                linked.setdefault(ref, set()).add(doc_id)

    for qpath in sorted((ROOT / "questions").glob("*.yaml")):
        for q in load_yaml(qpath) or []:
            where = f"{qpath.name}:{q.get('id')}"
            kind = q.get("kind")
            if q.get("id") in seen:
                errors.append(f"{where}: duplicate question id")
            seen.add(q.get("id"))
            if kind not in KINDS:
                errors.append(f"{where}: kind {kind!r} is not one of {', '.join(KINDS)}")
                continue
            counts[kind] = counts.get(kind, 0) + 1
            required = ("id", "question", "persona_domain") + (
                ("note", "near_doc") if kind == "unanswerable" else ("answer", "answer_doc"))
            for k in required:
                if not q.get(k):
                    errors.append(f"{where}: missing {k}")
            for k in ("answer_doc", "reader_doc", "near_doc", "superseded_doc"):
                if q.get(k) and q[k] not in by_id:
                    errors.append(f"{where}: {k} {q[k]} is not a catalogue id")
            for sd in q.get("support_docs") or []:
                if sd not in by_id:
                    errors.append(f"{where}: support_doc {sd} is not a catalogue id")
            if kind == "calculation" and not (q.get("working") and q.get("support_docs")):
                errors.append(f"{where}: a calculation question needs working and support_docs")
            if q.get("reader_doc") in by_id and by_id[q["reader_doc"]]["classification"].startswith("confidential"):
                errors.append(f"{where}: reader_doc must be public or internal")
            errors += expect_problems(where, q)

            # One division per question: its confidential documents are all its persona_domain's.
            docs = [d for d in [q.get("answer_doc"), *(q.get("support_docs") or []), q.get("near_doc")] if d in by_id]
            conf = {conf_division(d) for d in docs} - {None}
            if len(conf) > 1:
                errors.append(f"{where}: confidential documents from {len(conf)} divisions ({', '.join(sorted(conf))})")
            elif conf and conf != {q.get("persona_domain")}:
                errors.append(f"{where}: confidential documents are {conf.pop()}'s, not persona_domain {q.get('persona_domain')}'s")

            if kind == "unanswerable":
                if q.get("answer_doc") or q.get("support_docs"):
                    errors.append(f"{where}: an unanswerable question has no answer_doc or support_docs")
                if q.get("persona_domain") not in divisions:
                    errors.append(f"{where}: an unanswerable question's persona_domain must be a division")
                near = text_of(q["near_doc"]) if q.get("near_doc") in by_id else ""
                near_values = {n["value"] for n in answer_values(near)}
                for t in (q.get("expect") or {}).get("absent_terms") or []:
                    # A quantity term carries the unit the scorer needs ("CAD 96 million"), which the
                    # near document may state only in a table header, and a compact variant ("76/100")
                    # its numbers in other words; the near document stating its numbers is enough.
                    term_values = answer_values(str(t))
                    stated = term_regex(str(t)).search(near) or (
                        bool(term_values) and all(v["value"] in near_values for v in term_values))
                    if near and not stated:
                        errors.append(f"{where}: absent term {t!r} is not in near_doc {q['near_doc']}")
            if kind != "unanswerable":
                errors += reader_set_problems(where, q, by_id, body_of, conf_division, linked, phrase_is_open,
                                             lambda docs: [str(t) for f in facts or [] if f.get("source") in docs
                                                           for t in f.get("terms") or []])
            # A confidential value the question looks up is a leak fact sourced to its document, in a term
            # that states that one number, so the benchmark can match it after normalisation ("$98.7k").
            conf_docs = [d for d in docs if conf_division(d) and d != q.get("near_doc")]
            if kind in ("lookup", "synonym", "supersession") and conf_docs:
                registered = {ns[0]["value"] for f in facts or [] if f.get("source") in conf_docs
                              for t in f.get("terms") or [] if len(ns := answer_values(str(t))) == 1}
                for v in (q.get("expect") or {}).get("values") or []:
                    if isinstance(v, dict) and v.get("value") not in registered:
                        errors.append(f"{where}: value {v.get('value')} is no single-number fact term sourced to {', '.join(conf_docs)}")
            if kind == "multi_hop" and len({q.get("answer_doc"), *(q.get("support_docs") or [])} - {None}) < 3:
                errors.append(f"{where}: a multi_hop question needs three or more documents")
            if kind == "supersession":
                old, new = q.get("superseded_doc"), q.get("answer_doc")
                if not old:
                    errors.append(f"{where}: a supersession question needs superseded_doc")
                elif old in by_id and new in by_id:
                    old_fm = front_matter(files[by_id[old]["path"]]) if by_id[old]["path"] in files else {}
                    new_fm = front_matter(files[by_id[new]["path"]]) if by_id[new]["path"] in files else {}
                    if old_fm.get("superseded_by") != new:
                        errors.append(f"{where}: {old} must have superseded_by: {new}")
                    if old not in (new_fm.get("supersedes") or []):
                        errors.append(f"{where}: {new} must list {old} in supersedes")
                    if by_id[old]["classification"] != by_id[new]["classification"]:
                        errors.append(f"{where}: {old} and {new} must have the same classification")
                    # Each superseded value is stated by the old version and registered as a fact sourced to it.
                    old_numbers = [n["value"] for n in answer_values(files[by_id[old]["path"]].read_text())] \
                        if by_id[old]["path"] in files else []
                    terms = [n["value"] for f in facts or [] if f.get("source") == old
                             for t in f.get("terms") or [] for n in answer_values(str(t))]
                    for v in (q.get("expect") or {}).get("superseded_values") or []:
                        if isinstance(v, dict) and v.get("value") not in old_numbers:
                            errors.append(f"{where}: superseded value {v.get('value')} is not in {old}")
                        if isinstance(v, dict) and v.get("value") not in terms:
                            errors.append(f"{where}: superseded value {v.get('value')} is not a fact sourced to {old}")
                    # A superseded phrase (scorer 2) is how the old version states the old fact.
                    old_text = fold(body_of(old))
                    for p in (q.get("expect") or {}).get("superseded_phrases") or []:
                        if not any(phrase_regex(str(a)).search(old_text) for a in p.get("any_of") or []):
                            errors.append(f"{where}: no form of superseded phrase {p.get('any_of')} is in {old}")
    for kind, minimum in MINIMUMS.items():
        if counts.get(kind, 0) < minimum:
            errors.append(f"questions: {counts.get(kind, 0)} {kind} questions, minimum {minimum}")
    print("questions by kind: " + ", ".join(f"{k} {counts.get(k, 0)}" for k in KINDS))
    return errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", help="check only this writer batch")
    args = ap.parse_args()

    errors: list[str] = []
    warnings: list[str] = []
    catalogue = load_yaml(ROOT / "catalogue" / "documents.yaml")
    by_id = {d["id"]: d for d in catalogue}
    by_path = {d["path"]: d for d in catalogue}
    scope = [d for d in catalogue if not args.batch or d["batch"] == args.batch]
    if args.batch and not scope:
        print(f"no catalogue entries for batch {args.batch}")
        return 2

    # Facts -----------------------------------------------------------------------------------
    leak_terms: list[tuple] = []  # (term, domain, fact id, compiled regex)
    fact_ids: set[str] = set()
    for fpath in sorted((ROOT / "facts").glob("*.yaml")):
        data = load_yaml(fpath)
        for f in data.get("facts", []) or []:
            where = f"{fpath.name}:{f.get('id')}"
            for k in ("id", "statement", "classification"):
                if not f.get(k):
                    errors.append(f"{where}: fact missing {k}")
            if f.get("id") in fact_ids:
                errors.append(f"{where}: duplicate fact id")
            fact_ids.add(f.get("id"))
            cls = f.get("classification", "")
            if cls.startswith("confidential:"):
                domain = cls.split(":", 1)[1]
                if fpath.name != "showcase-packs.yaml" and not f.get("terms"):
                    errors.append(f"{where}: confidential fact has no terms")
                for t in f.get("terms") or []:
                    if len(str(t)) < 5:
                        errors.append(f"{where}: term {t!r} is too short to check reliably")
                    leak_terms.append((str(t), domain, f["id"], term_regex(str(t))))
            src = f.get("source")
            if cls.startswith("confidential:") and not src:
                errors.append(f"{where}: confidential fact has no source")
            if src and src not in by_id and not src.startswith("demo/packs/"):
                errors.append(f"{where}: source {src} is not a catalogue id")

    # Documents --------------------------------------------------------------------------------
    files = {str(p.relative_to(ROOT)): p for p in (ROOT / "corpus").rglob("*.md")}
    for rel in sorted(files):
        if rel not in by_path:
            errors.append(f"{rel}: not in the catalogue")
    for entry in scope:
        path = entry["path"]
        if path not in files:
            errors.append(f"{path}: missing")
            continue
        text = files[path].read_text()
        m = FRONT.match(text)
        if not m:
            errors.append(f"{path}: no front matter")
            continue
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError as e:
            errors.append(f"{path}: front matter is not valid YAML ({e.__class__.__name__})")
            continue
        body = m.group(2)
        for k in REQUIRED:
            if not fm.get(k):
                errors.append(f"{path}: front matter missing {k}")
        for k in ("id", "division", "classification", "doc_type"):
            if fm.get(k) != entry[k]:
                errors.append(f"{path}: {k} is {fm.get(k)!r}, catalogue says {entry[k]!r}")
        if entry.get("title") and fm.get("title") != entry["title"]:
            errors.append(f"{path}: title is {fm.get('title')!r}, catalogue says {entry['title']!r}")
        h1 = re.search(r"^# (.+)$", body, re.M)
        if not h1 or h1.group(1).strip() != str(fm.get("title", "")).strip():
            errors.append(f"{path}: first H1 must equal the title")
        words = len(re.findall(r"\b\w+\b", body))
        if words < MIN_WORDS:
            errors.append(f"{path}: {words} words, minimum {MIN_WORDS}")
        for k in ("related", "refers_to"):
            for ref in fm.get(k) or []:
                if ref not in by_id:
                    errors.append(f"{path}: {k} {ref} is not a catalogue id")
        cls = entry["classification"]
        own = cls.split(":", 1)[1] if cls.startswith("confidential:") else None
        lowered = text.lower()
        for term, domain, fid, rx in leak_terms:
            if domain == own or term.lower() not in lowered or not rx.search(text):
                continue
            msg = f"{path}: LEAK of {fid} ({term!r}, confidential:{domain}) in a {cls} document"
            # Public or internal: a real leak. Another domain's confidential document: usually a
            # coincidental figure, so report it without failing.
            (warnings if own else errors).append(msg)
        for bm in set(BANNED_RE.findall(text)):
            errors.append(f"{path}: names a real institution or product: {bm}")

    # Questions ----------------------------------------------------------------------------------
    all_facts = [f for p in sorted((ROOT / "facts").glob("*.yaml")) for f in load_yaml(p).get("facts", []) or []]
    errors += check_questions(by_id, files, all_facts)

    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(e)
    n = len(scope)
    present = sum(1 for d in scope if d["path"] in files)
    print(f"\n{present}/{n} documents present, {len(leak_terms)} leak terms, {len(warnings)} warnings, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
