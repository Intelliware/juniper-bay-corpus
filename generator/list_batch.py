"""Print one writer batch's catalogue entries, or the list of batches.

    uv run --with pyyaml python generator/list_batch.py            # batches and sizes
    uv run --with pyyaml python generator/list_batch.py retail     # entries in a batch
"""

import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
docs = yaml.safe_load((ROOT / "catalogue" / "documents.yaml").read_text())

if len(sys.argv) < 2:
    for batch, n in sorted(Counter(d["batch"] for d in docs).items()):
        print(f"{batch}: {n}")
    sys.exit(0)

entries = [d for d in docs if d["batch"] == sys.argv[1]]
for d in entries:
    done = "DONE " if (ROOT / d["path"]).exists() else ""
    print(f"- {done}{d['id']}  [{d['classification']}, {d['doc_type']}]  -> {d['path']}")
    print(f"  title: {d['title'] or '(choose one)'}  owner: {d['owner']}")
    for k in ("systems", "products", "policies", "committees", "refers_to"):
        if d.get(k):
            print(f"  {k}: {', '.join(d[k])}")
    print(f"  brief: {d['brief']}")
print(f"\n{len(entries)} entries in batch {sys.argv[1]}")
