#!/usr/bin/env python3
"""Δείχνει τι μένει να συμπληρωθεί στο handbook.

Χρήση:
    python scripts/list_todos.py

Ψάχνει:
  - μπλοκ `!!! todo` στις σελίδες του docs/
  - κενά πεδία (source_url, collection_code, refresh) στο data/datasets.yaml
"""
from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TODO_RE = re.compile(r'^!!! todo(?:\s+"([^"]*)")?', re.MULTILINE)
FENCE_RE = re.compile(r"^(`{3,})[^\n]*\n.*?^\1\s*$", re.MULTILINE | re.DOTALL)


def main() -> None:
    total = 0
    print("== Σελίδες ==")
    for md in sorted((ROOT / "docs").rglob("*.md")):
        if md.name == "catalog.md":
            continue
        text = FENCE_RE.sub("", md.read_text(encoding="utf-8"))  # αγνόησε παραδείγματα σε code blocks
        hits = TODO_RE.findall(text)
        if hits:
            total += len(hits)
            rel = md.relative_to(ROOT)
            print(f"{rel}  ({len(hits)})")
            for title in hits:
                print(f"    - {title or 'Προς συμπλήρωση'}")

    print("\n== data/datasets.yaml ==")
    items = yaml.safe_load((ROOT / "data" / "datasets.yaml").read_text(encoding="utf-8"))
    for field in ("collection_code", "refresh", "source_url"):
        empty = [d["id"] for d in items if not d.get(field)]
        total += len(empty)
        print(f"{field}: λείπει σε {len(empty)}/{len(items)}")
    unconfirmed = [d["id"] for d in items if not d.get("kind_confirmed")]
    print(f"kind (τύπος πηγής) ανεπιβεβαίωτο: {len(unconfirmed)}/{len(items)}")
    print(f"\nΣύνολο εκκρεμοτήτων: {total}")


if __name__ == "__main__":
    main()
