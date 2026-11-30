"""Regenerate corpus documents with the Claude API.

The first release was written by Claude subagents following generator/WRITING.md. This script does
the same job unattended, one catalogue entry per request, so documents can be regenerated or new
catalogue entries filled in later.

    export ANTHROPIC_API_KEY=...        # or `ant auth login`
    uv run --with anthropic --with pyyaml python generator/generate.py --batch hr            # missing docs only
    uv run --with anthropic --with pyyaml python generator/generate.py --id hybrid-work --force
    uv run --with pyyaml python checks/check.py --batch hr

Each response holds the document, then a line `=====FACTS=====`, then a YAML list of the confidential
facts it states (empty for public and internal documents). Facts are appended to facts/<batch>.yaml.
Question-and-answer pairs are not generated; write them by hand or with a subagent.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import anthropic
import yaml

ROOT = Path(__file__).resolve().parent.parent
SEPARATOR = "=====FACTS====="


def system_prompt() -> list[dict]:
    """WRITING.md plus the world model. Identical for every request, so it is cached."""
    parts = [(ROOT / "generator" / "WRITING.md").read_text()]
    for name in ("bank", "systems", "products", "policies", "committees", "regulations"):
        parts.append(f"## _data/{name}.yml\n\n```yaml\n{(ROOT / '_data' / f'{name}.yml').read_text()}\n```")
    parts.append(f"## facts/showcase-packs.yaml\n\n```yaml\n{(ROOT / 'facts' / 'showcase-packs.yaml').read_text()}\n```")
    parts.append(
        "You write one corpus document per request. Reply with the complete Markdown file (front matter "
        f"first), then a line containing only {SEPARATOR}, then a YAML list of the confidential facts the "
        "document states in the format WRITING.md gives (`[]` for public and internal documents). No other text."
    )
    return [{"type": "text", "text": "\n\n".join(parts), "cache_control": {"type": "ephemeral"}}]


def user_prompt(entry: dict, catalogue: list[dict], known_terms: list[str]) -> str:
    same_division = [f"- {d['id']}: {d['title'] or d['doc_type']} [{d['classification']}]"
                     for d in catalogue if d["division"] == entry["division"] and d["id"] != entry["id"]]
    return (
        f"Write this catalogue entry:\n\n```yaml\n{yaml.safe_dump(entry, sort_keys=False)}```\n\n"
        f"Other documents in the division you can cite by id and title:\n" + "\n".join(same_division[:150]) +
        "\n\nThese terms are already registered as confidential facts elsewhere. Don't use them in a public or "
        "internal document, and don't reuse them as your own figures:\n" + ", ".join(known_terms)
    )


def known_terms() -> list[str]:
    terms = []
    for f in (ROOT / "facts").glob("*.yaml"):
        for fact in (yaml.safe_load(f.read_text()) or {}).get("facts", []) or []:
            terms += [str(t) for t in fact.get("terms") or []]
    return sorted(set(terms))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch")
    ap.add_argument("--id", action="append", default=[])
    ap.add_argument("--force", action="store_true", help="overwrite documents that exist")
    ap.add_argument("--model", default="claude-opus-5-5")
    ap.add_argument("--effort", default="medium", choices=["low", "medium", "high", "xhigh", "max"])
    args = ap.parse_args()

    catalogue = yaml.safe_load((ROOT / "catalogue" / "documents.yaml").read_text())
    todo = [d for d in catalogue
            if (d["id"] in args.id or (args.batch and d["batch"] == args.batch))
            and (args.force or not (ROOT / d["path"]).exists())]
    if not todo:
        print("nothing to generate")
        return 0

    client = anthropic.Anthropic()
    system = system_prompt()
    for entry in todo:
        try:
            response = client.beta.messages.create(
                model=args.model,
                max_tokens=16000,
                system=system,
                output_config={"effort": args.effort},
                betas=["server-side-fallback-2026-07-01"],
                fallbacks="default",  # re-runs a declined request on a fallback model
                messages=[{"role": "user", "content": user_prompt(entry, catalogue, known_terms())}],
            )
        except anthropic.RateLimitError:
            print("rate limited; stopping. Re-run to continue (existing documents are skipped).")
            return 1
        except anthropic.APIStatusError as e:
            print(f"{entry['id']}: API error {e.status_code}: {e.message}")
            continue
        if response.stop_reason in ("refusal", "max_tokens"):
            print(f"{entry['id']}: stopped ({response.stop_reason}); skipped")
            continue
        text = "".join(b.text for b in response.content if b.type == "text")
        doc, _, facts_yaml = text.partition(SEPARATOR)
        path = ROOT / entry["path"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(doc.strip() + "\n")
        facts = yaml.safe_load(facts_yaml) or []
        if facts:
            fpath = ROOT / "facts" / f"{entry['batch']}.yaml"
            data = yaml.safe_load(fpath.read_text()) if fpath.exists() else None
            data = data or {"facts": []}
            data["facts"] = [f for f in data["facts"] if f.get("source") != entry["id"]] + facts
            fpath.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=120))
        print(f"{entry['id']}: written, {len(facts)} facts ({response.usage.output_tokens} output tokens)")
    print("Now run checks/check.py and fix any errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
