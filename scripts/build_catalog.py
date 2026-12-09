#!/usr/bin/env python3
"""Παράγει το docs/datasets/catalog.md από το data/datasets.yaml.

Χρήση:
    python scripts/build_catalog.py

Τρέχει και αυτόματα σε κάθε `mkdocs build` / `mkdocs serve` (scripts/mkdocs_hooks.py).
"""
from __future__ import annotations

import re
from collections import defaultdict
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "datasets.yaml"
OUT = ROOT / "docs" / "datasets" / "catalog.md"
HF = "https://huggingface.co/datasets/glossAPI/"

CATEGORIES = {
    "public": "Δημόσια διοίκηση, νομοθεσία, πολιτική",
    "academic": "Ακαδημαϊκά αποθετήρια και περιοδικά",
    "education": "Εκπαίδευση",
    "literature": "Λογοτεχνία, κλασικά και θρησκευτικά κείμενα",
    "media": "Τύπος και μέσα ενημέρωσης",
    "civil-society": "Οργανισμοί και κοινωνία των πολιτών",
    "language-resources": "Λεξικά και γλωσσικοί πόροι",
    "training": "Δεδομένα εκπαίδευσης μοντέλων",
}

KINDS = {
    "live": "ζωντανή πηγή",
    "growing": "μεγαλώνει περιοδικά",
    "static": "στατικό",
    "derived": "παράγωγο",
}

REQUIRED_TO_FILL = ["source_url", "collection_code", "refresh"]


def fmt_tokens(n: int | None) -> str:
    if not n:
        return "—"
    if n >= 1_000_000_000:
        num, unit = f"{n / 1e9:.1f}", "δισ."
    elif n >= 1_000_000:
        num, unit = f"{n / 1e6:.1f}", "εκ."
    else:
        num, unit = f"{n / 1e3:.0f}", "χιλ."
    return f"{num.replace('.', ',')} {unit}"  # ελληνική υποδιαστολή


def norm_license(s: str | None) -> str | None:
    """Κανονικοποίηση άδειας ώστε να συγκρίνονται HF και site."""
    if not s:
        return None
    t = s.strip().lower()
    t = t.replace("creative commons attribution share alike", "cc-by-sa")
    t = re.sub(r"[\s_]+", "-", t)
    t = t.replace("cc-by-4.0", "cc-by-4.0")
    t = re.sub(r"-4$", "-4.0", t)
    return t


def license_cell(d: dict) -> str:
    hf, site = d.get("license_hf"), d.get("license_site")
    nh, ns = norm_license(hf), norm_license(site)
    hf_txt = f"`{hf}`" if hf else "_καμία_"
    site_txt = f"`{site}`" if site else "—"
    flag = ""
    if d["category"] != "training":
        if nh is None or ns in (None, "cc") or nh != ns:
            flag = " ⚠️"
    return f"{hf_txt} / {site_txt}{flag}"


def link_or_missing(url: str | None, label: str = "link") -> str:
    return f"[{label}]({url})" if url else "❓"


def main() -> None:
    items = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    by_cat: dict[str, list[dict]] = defaultdict(list)
    for d in items:
        by_cat[d["category"]].append(d)

    corpus = [d for d in items if d["category"] != "training"]
    total_tokens = sum(d.get("tokens") or 0 for d in corpus)
    missing = {k: sum(1 for d in items if not d.get(k)) for k in REQUIRED_TO_FILL}
    lic_flags = sum(1 for d in corpus if "⚠️" in license_cell(d))
    kind_counts = defaultdict(int)
    for d in items:
        kind_counts[d.get("kind")] += 1
    unconfirmed = sum(1 for d in items if not d.get("kind_confirmed"))

    L: list[str] = []
    L.append("<!-- ΠΑΡΑΓΕΤΑΙ ΑΥΤΟΜΑΤΑ από data/datasets.yaml με scripts/build_catalog.py — μην το επεξεργάζεστε με το χέρι -->")
    L.append("# Κατάλογος datasets\n")
    L.append(
        f"**{len(items)} datasets** στο Hugging Face: {len(corpus)} σώματα κειμένων "
        f"(περίπου **{fmt_tokens(total_tokens)} tokens** συνολικά) και "
        f"{len(items) - len(corpus)} σύνολα δεδομένων εκπαίδευσης μοντέλων.\n"
    )
    L.append(f"_Τελευταία παραγωγή σελίδας: {date.today().isoformat()}._\n")

    L.append('!!! todo "Τι λείπει ακόμη από τον κατάλογο"')
    L.append(f"    - **Κώδικας συλλογής**: λείπει για {missing['collection_code']} από {len(items)} datasets.")
    L.append(f"    - **Τρόπος ενημέρωσης**: λείπει για {missing['refresh']} από {len(items)}.")
    L.append(f"    - **URL αρχικής πηγής**: λείπει για {missing['source_url']} από {len(items)}.")
    L.append(f"    - **Άδεια**: {lic_flags} datasets έχουν ⚠️ (διαφορά ή ασάφεια μεταξύ κάρτας HF και site) — βλ. [Άδειες & νομικά](../workflow/licensing.md).")
    L.append(f"    - **Τύπος πηγής**: {unconfirmed} από {len(items)} είναι ακόμη εκτίμηση και θέλουν επιβεβαίωση.")
    L.append("")
    L.append("    Συμπληρώνετε στο `data/datasets.yaml`· η σελίδα ξαναχτίζεται μόνη της.\n")

    L.append("## Πώς διαβάζεται ο πίνακας\n")
    L.append("- **Άδεια**: `άδεια στην κάρτα HF` / `άδεια στο glossapi.gr`. Το ⚠️ σημαίνει ότι δεν συμφωνούν ή ότι η μία είναι ασαφής (π.χ. σκέτο «CC»).")
    L.append("- **Τύπος**: " + "· ".join(f"_{v}_" for v in KINDS.values()) + ". Δείτε [Επικαιροποίηση](../updates/index.md).")
    L.append("- **Κώδικας** / **Ενημέρωση**: ❓ σημαίνει ότι δεν έχει καταγραφεί ακόμη.")
    L.append("- **Τελ. αλλαγή HF**: ημερομηνία τελευταίου commit στο repo του dataset κατά την προσυμπλήρωση.\n")

    for key, title in CATEGORIES.items():
        rows = by_cat.get(key)
        if not rows:
            continue
        cat_tokens = sum(d.get("tokens") or 0 for d in rows)
        L.append(f"## {title}\n")
        if cat_tokens:
            L.append(f"{len(rows)} datasets · {fmt_tokens(cat_tokens)} tokens\n")
        L.append("| Dataset | Περιγραφή | Άδεια (HF / site) | Μέγεθος | Tokens | Τύπος | Τελ. αλλαγή HF | Κώδικας | Ενημέρωση |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        for d in sorted(rows, key=lambda x: -(x.get("tokens") or 0)):
            name = f"[{d['id']}]({HF}{d['id']})"
            if d.get("recipe"):
                name += f" · [συνταγή](recipes/{d['recipe']}.md)"
            desc = d.get("title", "")
            kind = KINDS.get(d.get("kind"), "?")
            if not d.get("kind_confirmed"):
                kind += "*"
            refresh = d.get("refresh") or "❓"
            L.append(
                f"| {name} | {desc} | {license_cell(d)} | {d.get('size') or '—'} | "
                f"{fmt_tokens(d.get('tokens'))} | {kind} | {d.get('hf_modified') or '—'} | "
                f"{link_or_missing(d.get('collection_code'), 'κώδικας')} | {refresh} |"
            )
        L.append("")
    L.append("\\* Ο τύπος πηγής είναι εκτίμηση που δεν έχει επιβεβαιωθεί (`kind_confirmed: true` στο YAML).\n")

    notes = [d for d in items if d.get("notes")]
    if notes:
        L.append("## Σημειώσεις ανά dataset\n")
        for d in notes:
            L.append(f"- **{d['id']}**: {d['notes'].strip()}")
        L.append("")

    OUT.write_text("\n".join(L), encoding="utf-8")
    print(f"Γράφτηκε {OUT.relative_to(ROOT)} ({len(items)} datasets)")


if __name__ == "__main__":
    main()
