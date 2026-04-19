#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*://")


@dataclass(frozen=True)
class MissingLink:
    source_file: Path
    target: str


def iter_markdown_files(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*.md") if ".git" not in p.parts)


def is_external_target(target: str) -> bool:
    return bool(SCHEME_RE.match(target)) or target.startswith("mailto:")


def resolve_local_target(source_file: Path, target: str) -> Path | None:
    target = target.strip()
    if not target or target.startswith("#"):
        return None

    if is_external_target(target):
        return None

    target_no_anchor = target.split("#", 1)[0].strip()
    if not target_no_anchor:
        return None

    # Absolute paths like /assets/img.png are site-root paths; skip validation.
    if target_no_anchor.startswith("/"):
        return None

    # Query strings are uncommon in this repo; drop them if present.
    target_no_query = target_no_anchor.split("?", 1)[0]

    return (source_file.parent / target_no_query).resolve()


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(".")
    root = root.resolve()

    md_files = iter_markdown_files(root)

    missing: list[MissingLink] = []
    checked = 0

    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        for raw_target in LINK_RE.findall(text):
            resolved = resolve_local_target(md_file, raw_target)
            if resolved is None:
                continue

            checked += 1
            if not resolved.exists():
                missing.append(MissingLink(md_file.relative_to(root), raw_target.strip()))

    print(f"Scanned {len(md_files)} markdown files; checked {checked} local links.")

    if missing:
        print("Missing link targets:")
        for item in missing[:200]:
            print(f"- {item.source_file}: {item.target}")
        print(f"Total missing: {len(missing)}")
        return 1

    print("All good: no missing local link targets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
