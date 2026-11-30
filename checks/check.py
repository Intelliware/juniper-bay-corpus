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
- facts files and question files are well formed and point at real documents.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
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
    for qpath in sorted((ROOT / "questions").glob("*.yaml")):
        for q in load_yaml(qpath) or []:
            where = f"{qpath.name}:{q.get('id')}"
            for k in ("id", "question", "answer", "answer_doc", "persona_domain"):
                if not q.get(k):
                    errors.append(f"{where}: missing {k}")
            for k in ("answer_doc", "reader_doc"):
                if q.get(k) and q[k] not in by_id:
                    errors.append(f"{where}: {k} {q[k]} is not a catalogue id")
            for sd in q.get("support_docs") or []:
                if sd not in by_id:
                    errors.append(f"{where}: support_doc {sd} is not a catalogue id")
            if q.get("kind") == "calculation" and not (q.get("working") and q.get("support_docs")):
                errors.append(f"{where}: a calculation question needs working and support_docs")
            if q.get("reader_doc") in by_id and by_id[q["reader_doc"]]["classification"].startswith("confidential"):
                errors.append(f"{where}: reader_doc must be public or internal")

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
