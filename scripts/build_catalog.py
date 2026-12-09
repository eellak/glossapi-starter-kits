#!/usr/bin/env python3
"""Παράγει το docs/datasets/catalog.md από το data/datasets.yaml.

Χρήση:
    python scripts/build_catalog.py

Τρέχει και αυτόματα σε κάθε `mkdocs build` / `mkdocs serve` (scripts/mkdocs_hooks.py).
"""
from __future__ import annotations

import re
from collections import defaultdict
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
    "media": "Τύπος και ΜΜΕ",
    "civil-society": "Οργανισμοί και κοινωνία των πολιτών",
    "language-resources": "Λεξικά και γλωσσικοί πόροι",
    "training": "Training data μοντέλων",
}

KINDS = {
    "live": "ενεργή πηγή",
    "growing": "αυξάνεται περιοδικά",
    "static": "στατικό",
    "derived": "παράγωγο",
}


def fmt_tokens(n: int | None) -> str:
    if not n:
        return "—"
    if n >= 1_000_000_000:
        num, unit = f"{n / 1e9:.1f}", "δισ."
    elif n >= 1_000_000:
        num, unit = f"{n / 1e6:.1f}", "εκ."
    else:
        num, unit = f"{n / 1e3:.0f}", "χιλ."
    if num.endswith(".0"):
        num = num[:-2]
    return f"{num.replace('.', ',')} {unit}"  # ελληνική υποδιαστολή


def norm_license(s: str | None) -> str | None:
    """Κανονικοποίηση άδειας, ώστε να συγκρίνονται HF και site."""
    if not s:
        return None
    t = re.sub(r"[\s_]+", "-", s.strip().lower())
    return re.sub(r"-4$", "-4.0", t)


def license_flag(d: dict) -> bool:
    if d["category"] == "training":
        return False
    hf, site = norm_license(d.get("license_hf")), norm_license(d.get("license_site"))
    return hf is None or site in (None, "cc") or hf != site


def license_cell(d: dict) -> str:
    hf, site = d.get("license_hf"), d.get("license_site")
    hf_txt = f"`{hf}`" if hf else "_καμία_"
    site_txt = f"`{site}`" if site else "—"
    return f"{hf_txt} / {site_txt}" + (" ⚠️" if license_flag(d) else "")


def main() -> None:
    items = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    by_cat: dict[str, list[dict]] = defaultdict(list)
    for d in items:
        by_cat[d["category"]].append(d)

    corpus = [d for d in items if d["category"] != "training"]
    total_tokens = sum(d.get("tokens") or 0 for d in corpus)
    flagged = sum(1 for d in corpus if license_flag(d))

    L: list[str] = []
    L.append("<!-- Παράγεται αυτόματα από το data/datasets.yaml (scripts/build_catalog.py). Μην το αλλάζετε με το χέρι. -->")
    L.append("# Κατάλογος datasets\n")
    L.append(
        f"Ο οργανισμός [glossAPI στο Hugging Face](https://huggingface.co/glossAPI) έχει **{len(items)} datasets**: "
        f"{len(corpus)} σώματα κειμένων, με περίπου **{fmt_tokens(total_tokens)} tokens** συνολικά, "
        f"και {len(items) - len(corpus)} σύνολα training data για το μοντέλο Greek Apertus 8B.\n"
    )
    L.append("Στοιχεία: Δεκέμβριος 2026, από το Hugging Face και το [glossapi.gr](https://glossapi.gr).\n")

    L.append("## Πώς διαβάζεται ο πίνακας\n")
    L.append("- **Άδεια**: `dataset card στο HF` / `glossapi.gr`.")
    L.append(
        "- **Τύπος πηγής**: _ενεργή πηγή_ (νέο υλικό κάθε μέρα ή εβδομάδα) · _αυξάνεται περιοδικά_ "
        "(αποθετήρια, περιοδικά) · _στατικό_ (κλειστό σύνολο κειμένων) · _παράγωγο_ (training data). "
        "Ο τύπος ορίζει πόσο συχνά αξίζει [επικαιροποίηση](../updates/index.md)."
    )
    L.append("- **Τελ. αλλαγή**: το τελευταίο commit στο repo του dataset στο Hugging Face.\n")
    L.append("> [!WARNING]")
    L.append(
        f"> Σε **{flagged} από τα {len(corpus)}** σώματα κειμένων (σήμα ⚠️), η άδεια της dataset card και η άδεια του site "
        "δεν συμφωνούν, ή η μία είναι ασαφής (π.χ. σκέτο «CC»). Πριν χρησιμοποιήσετε ένα τέτοιο dataset, ελέγξτε τους όρους "
        "της αρχικής πηγής. Λεπτομέρειες: [Άδειες & νομικά](../workflow/licensing.md).\n"
    )

    for key, title in CATEGORIES.items():
        rows = by_cat.get(key)
        if not rows:
            continue
        cat_tokens = sum(d.get("tokens") or 0 for d in rows)
        L.append(f"## {title}\n")
        summary = f"{len(rows)} datasets"
        if cat_tokens:
            summary += f" · {fmt_tokens(cat_tokens)} tokens"
        L.append(summary + "\n")
        L.append("| Dataset | Περιεχόμενο | Άδεια (HF / site) | Μέγεθος | Tokens | Τύπος πηγής | Τελ. αλλαγή |")
        L.append("|---|---|---|---|---|---|---|")
        for d in sorted(rows, key=lambda x: -(x.get("tokens") or 0)):
            name = f"[{d['id']}]({HF}{d['id']})"
            if d.get("datasheet"):
                name += f" · [datasheet](datasheets/{d['datasheet']}.md)"
            L.append(
                f"| {name} | {d.get('title', '')} | {license_cell(d)} | {d.get('size') or '—'} | "
                f"{fmt_tokens(d.get('tokens'))} | {KINDS.get(d.get('kind'), '—')} | {d.get('hf_modified') or '—'} |"
            )
        L.append("")

    notes = [d for d in items if d.get("notes") or d.get("collection_code")]
    if notes:
        L.append("## Σημειώσεις\n")
        for d in notes:
            parts = []
            if d.get("notes"):
                parts.append(d["notes"].strip())
            if d.get("collection_code"):
                parts.append(f"Κώδικας: [{d['collection_code'].split('github.com/')[-1]}]({d['collection_code']})")
            L.append(f"- **{d['id']}**: " + " ".join(parts))
        L.append("")

    OUT.write_text("\n".join(L), encoding="utf-8")
    print(f"Γράφτηκε {OUT.relative_to(ROOT)} ({len(items)} datasets)")


if __name__ == "__main__":
    main()
