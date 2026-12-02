#!/usr/bin/env python3
"""Build the release archive: juniper-bay-corpus-<version>.tar.gz and its .sha256.

The archive is byte-for-byte reproducible: the same commit always gives the same
checksum, so a consumer (openCG's `make demo-seed CORPUS=juniper-bay@<version>`)
can pin it. Names are sorted; mtime, owner and mode are fixed; gzip carries no
timestamp or file name.

Usage: python checks/build_release.py <version> [OUT_DIR]   (version like 1.0.0)
"""

from __future__ import annotations

import gzip
import hashlib
import io
import re
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INCLUDE = ("corpus", "questions", "facts", "catalogue", "LICENSE", "README.md")
MTIME = 0


def files() -> list[Path]:
    out: list[Path] = []
    for name in INCLUDE:
        p = ROOT / name
        if p.is_dir():
            out += [f for f in p.rglob("*") if f.is_file() and f.name != ".DS_Store"]
        elif p.is_file():
            out.append(p)
        else:
            sys.exit(f"missing {name}")
    return sorted(out, key=lambda f: f.relative_to(ROOT).as_posix())


def build(version: str, out_dir: Path) -> Path:
    prefix = f"juniper-bay-corpus-{version}"
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for f in files():
            data = f.read_bytes()
            info = tarfile.TarInfo(f"{prefix}/{f.relative_to(ROOT).as_posix()}")
            info.size, info.mtime, info.mode = len(data), MTIME, 0o644
            info.uid = info.gid = 0
            info.uname = info.gname = ""
            tar.addfile(info, io.BytesIO(data))
    out_dir.mkdir(parents=True, exist_ok=True)
    archive = out_dir / f"{prefix}.tar.gz"
    with open(archive, "wb") as fh, gzip.GzipFile(filename="", mode="wb", fileobj=fh, mtime=MTIME) as gz:
        gz.write(raw.getvalue())
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    (out_dir / f"{archive.name}.sha256").write_text(f"{digest}  {archive.name}\n")
    print(f"{digest}  {archive}")
    return archive


def main(argv: list[str]) -> int:
    if len(argv) < 2 or not re.fullmatch(r"\d+\.\d+\.\d+", argv[1]):
        print(__doc__, file=sys.stderr)
        return 2
    build(argv[1], Path(argv[2]) if len(argv) > 2 else ROOT / "dist")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
