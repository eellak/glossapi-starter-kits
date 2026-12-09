<div align="center">

# GlossAPI Starter Kits

**Ανοιχτά δεδομένα ελληνικής γλώσσας για την τεχνητή νοημοσύνη**<br>
Ο οδηγός για όποιον θέλει να συνεχίσει το GlossAPI, εθελοντικά ή επαγγελματικά

[![Datasets](https://img.shields.io/badge/datasets-47-1f6feb)](docs/datasets/catalog.md)
[![Tokens](https://img.shields.io/badge/tokens-56.9B-1f6feb)](docs/datasets/catalog.md)
[![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-glossAPI-ffcc4d)](https://huggingface.co/glossAPI)
[![Code](https://img.shields.io/badge/code-EUPL%201.2-2ea043)](https://github.com/eellak/glossAPI)
[![Discord](https://img.shields.io/badge/Discord-community-5865F2?logo=discord&logoColor=white)](https://discord.gg/TY69npdMwM)
[![Status](https://img.shields.io/badge/status-community%20maintained-f0883e)](docs/status.md)

[**Starter kits**](docs/start/index.md) · [**Datasets**](docs/datasets/index.md) · [**Κώδικας**](docs/code/index.md) · [**Γλωσσολογικά**](docs/linguistics/index.md) · [**Workflow**](docs/workflow/index.md) · [**Συνέχεια**](docs/continuity/index.md)

</div>

---

## Τι είναι το GlossAPI

Το **[GlossAPI](https://glossapi.gr)** είναι project της **[ΕΕΛΛΑΚ / GFOSS](https://eellak.gr)** με έναν στόχο: να υπάρχουν ανοιχτά, καθαρά και καλά τεκμηριωμένα **ελληνικά δεδομένα** για την εκπαίδευση και την αξιολόγηση γλωσσικών μοντέλων.

Για να το πετύχει, το project:

- 📚 **συγκεντρώνει** ελληνικά κείμενα από δημόσιους φορείς, πανεπιστήμια, αρχεία, ΜΜΕ και οργανισμούς,
- 🧹 τα **καθαρίζει** με δικό του ανοιχτό pipeline, που καταλαβαίνει τα ιδιαίτερα προβλήματα των ελληνικών PDF,
- 🤗 τα **δημοσιεύει** ως ανοιχτά datasets στο Hugging Face,
- 🧠 και τα **αξιοποιεί** σε ανοιχτά μοντέλα, όπως το Greek Apertus 8B.

Αυτό το repo συγκεντρώνει όλα όσα χρειάζεται όποιος θέλει να συνεχίσει: τι έχει δημοσιευτεί, πώς είναι φτιαγμένο, πώς δουλεύει η ομάδα, πώς επικαιροποιούνται τα datasets, και από πού να ξεκινήσει ανάλογα με το προφίλ του.

> [!IMPORTANT]
> **Κατάσταση, Δεκέμβριος 2026:** το GlossAPI δεν έχει πλέον χρηματοδοτούμενη ομάδα. Κώδικας, datasets και μοντέλα μένουν **δημόσια και διαθέσιμα**, και το project είναι ανοιχτό σε όποιον θέλει να το συνεχίσει. [Τι σημαίνει αυτό →](docs/status.md)

---

## Το GlossAPI σε αριθμούς

<table>
<tr>
<td align="center" width="25%"><h2>47</h2>ανοιχτά datasets<br>ελληνικού κειμένου</td>
<td align="center" width="25%"><h2>56,9 δισ.</h2>tokens</td>
<td align="center" width="25%"><h2>3</h2>ανοιχτά μοντέλα</td>
<td align="center" width="25%"><h2>0.2.0</h2>έκδοση του pipeline<br>(Νοέμβριος 2026)</td>
</tr>
</table>

| Θεματική ενότητα | Datasets | Tokens |
|---|:---:|---:|
| 🏛️ Δημόσια διοίκηση, νομοθεσία, πολιτική | 9 | 38 δισ. |
| 🎓 Ακαδημαϊκά αποθετήρια και περιοδικά | 13 | 16,9 δισ. |
| 📖 Εκπαίδευση | 5 | 827 εκ. |
| 🤝 Οργανισμοί και κοινωνία των πολιτών | 7 | 778,8 εκ. |
| 📰 Τύπος και ΜΜΕ | 3 | 179 εκ. |
| 📜 Λογοτεχνία, κλασικά και θρησκευτικά κείμενα | 8 | 147,7 εκ. |
| 🔤 Λεξικά και γλωσσικοί πόροι | 2 | 7,8 εκ. |

### Τα μεγαλύτερα datasets

| Dataset | Περιεχόμενο | Tokens |
|---|---|---:|
| [diavgeia](https://huggingface.co/datasets/glossAPI/diavgeia) | Αποφάσεις του δημόσιου τομέα από τη Διαύγεια | 36,8 δισ. |
| [openarchives.gr](https://huggingface.co/datasets/glossAPI/openarchives.gr) | Ελληνικά αποθετήρια μέσω του OpenArchives.gr | 7,9 δισ. |
| [Greek_PhD_Theses_Corpus](https://huggingface.co/datasets/glossAPI/Greek_PhD_Theses_Corpus) | Ελληνικές διδακτορικές διατριβές, 1975–2025 | 5,3 δισ. |
| [Apothetirio_Pergamos](https://huggingface.co/datasets/glossAPI/Apothetirio_Pergamos) | Εργασίες ελληνικών πανεπιστημίων (Πέργαμος) | 819 εκ. |
| [psepheda](https://huggingface.co/datasets/glossAPI/psepheda) | Ψηφίδα, Πανεπιστήμιο Μακεδονίας | 769 εκ. |
| [libduth](https://huggingface.co/datasets/glossAPI/libduth) | Ιδρυματικό αποθετήριο ΔΠΘ | 716 εκ. |
| [pandemos](https://huggingface.co/datasets/glossAPI/pandemos) | Πάνδημος, Πάντειο Πανεπιστήμιο | 697 εκ. |
| [eurlex-greek-legislation](https://huggingface.co/datasets/glossAPI/eurlex-greek-legislation) | Ευρωπαϊκή νομοθεσία στα ελληνικά (EUR-Lex) | 604 εκ. |

👉 Όλα τα datasets, με άδειες, μεγέθη και τύπο πηγής: **[Κατάλογος datasets](docs/datasets/catalog.md)**

---

## Πώς λειτουργεί

```mermaid
flowchart LR
    S["🌐 Πηγές<br/>Διαύγεια, αποθετήρια,<br/>ΜΜΕ, αρχεία"] --> C["⬇️ Συλλογή"]
    C --> P["🧹 Pipeline glossAPI<br/>extract · clean · OCR<br/>section · annotate"]
    P --> Q["👀 Ανθρώπινος έλεγχος<br/>(human-in-the-loop)"]
    Q --> H["🤗 Hugging Face<br/>ανοιχτά datasets"]
    H --> M["🧠 Μοντέλα<br/>Greek Apertus 8B"]
    H -. επικαιροποίηση .-> C
```

1. **Επιλέγεται μια πηγή** ελληνικού κειμένου, και ελέγχεται αν επιτρέπεται η αναδημοσίευσή της.
2. **Το υλικό συλλέγεται**, από API, με μαζική λήψη ή με scraping.
3. **Το [pipeline glossAPI](https://github.com/eellak/glossAPI)** εξάγει το κείμενο, ελέγχει αν είναι έγκυρα ελληνικά, και στέλνει σε OCR μόνο τις σελίδες που το χρειάζονται.
4. **Άνθρωποι διαβάζουν δείγματα** πριν από τη δημοσίευση.
5. **Το dataset δημοσιεύεται** στο Hugging Face, με dataset card και άδεια.
6. **Οι ενεργές πηγές επικαιροποιούνται** ανά διαστήματα.

Αναλυτικά: [Workflow](docs/workflow/index.md) · [Επικαιροποίηση](docs/updates/index.md)

---

## Starter kits

Διαλέξτε από πού θα ξεκινήσετε, ανάλογα με το τι ξέρετε και τι θέλετε να κάνετε:

| | Starter kit | Για ποιον | Τι θα έχετε κάνει στο τέλος |
|:---:|---|---|---|
| 💻 | **[Developer](docs/start/developer.md)** | Ξέρετε Python και θέλετε να βελτιώσετε το pipeline | Τοπική εγκατάσταση, κατανόηση του pipeline, πρώτο pull request |
| 🗄️ | **[Data engineer](docs/start/data-engineer.md)** | Θέλετε να επικαιροποιήσετε datasets ή να προσθέσετε νέες πηγές | Μια νέα έκδοση dataset, σωστά δημοσιευμένη και τεκμηριωμένη |
| 🔤 | **[Γλωσσολόγος](docs/start/linguist.md)** | Σας ενδιαφέρει η ποιότητα και η ποικιλία του ελληνικού κειμένου | Εικόνα της ποιότητας των δεδομένων, πρώτη συνεισφορά σε annotation |
| 🎓 | **[Εθελοντές & πρακτική](docs/start/internship.md)** | Φοιτητές, εθελοντές, επιβλέποντες πρακτικής, Google Summer of Code | Onboarding, ιδέες για θέματα πρακτικής, πρώτη δουλειά |

> [!TIP]
> Δεν ξέρετε από πού να ξεκινήσετε; Διαβάστε τα **[πρώτα 30 λεπτά](docs/start/index.md#για-όλους-τα-πρώτα-30-λεπτά)** και συστηθείτε στο [Discord](https://discord.gg/TY69npdMwM).

---

## Γρήγορη εκκίνηση

### Φόρτωση ενός dataset

```python
from datasets import load_dataset

ds = load_dataset("glossAPI/Wikisource_Greek_texts", split="train")
print(ds[0])
```

Τα περισσότερα datasets είναι gated με αυτόματη έγκριση: αποδεχτείτε τους όρους στη σελίδα του dataset στο Hugging Face και συνδεθείτε με `huggingface-cli login`.

### Εκτέλεση του pipeline σε δικά σας PDF

```bash
git clone https://github.com/eellak/glossAPI.git && cd glossAPI
python3 -m venv .venv && source .venv/bin/activate
pip install -e .          # χρειάζεται Rust toolchain
```

```python
from pathlib import Path
from glossapi import Corpus

def main():
    corpus = Corpus(Path("my_pdfs"), Path("output"))
    corpus.extract(input_format="pdf")
    corpus.clean()

if __name__ == "__main__":
    main()
```

Ολόκληρος ο οδηγός: [Οι πρώτες 2 ώρες με τον κώδικα](docs/code/first-steps.md)

---

## Οδηγός του repo

| Ενότητα | Τι θα βρείτε |
|---|---|
| 🚀 **[Starter kits](docs/start/index.md)** | Διαδρομές ανά προφίλ: developer, data engineer, γλωσσολόγος, εθελοντές και πρακτική |
| 📊 **[Datasets](docs/datasets/index.md)** | [Κατάλογος](docs/datasets/catalog.md) όλων των datasets, [μοντέλα](docs/datasets/models.md), [datasheets](docs/datasets/datasheets/index.md), [templates](docs/datasets/templates/dataset-card.md) |
| 🔄 **[Επικαιροποίηση](docs/updates/index.md)** | [Runbook](docs/updates/runbook.md), [εκδόσεις & changelog](docs/updates/versioning.md), [checklist δημοσίευσης](docs/updates/publish-checklist.md) |
| ⚙️ **[Κώδικας](docs/code/index.md)** | Χάρτης του pipeline, [πρώτα βήματα](docs/code/first-steps.md), [κατάσταση & περιορισμοί](docs/code/state.md) |
| 🔤 **[Γλωσσολογικά](docs/linguistics/index.md)** | Ποιότητα ελληνικού κειμένου, [ποικιλίες](docs/linguistics/varieties.md), [annotation guidelines](docs/linguistics/annotation.md) |
| 🧭 **[Workflow](docs/workflow/index.md)** | Ο κύκλος ζωής ενός dataset, [εργαλεία & συμβάσεις](docs/workflow/tools.md), [άδειες & νομικά](docs/workflow/licensing.md) |
| 🔑 **[Συνέχεια](docs/continuity/index.md)** | Πόροι και πρόσβαση, σημεία προσοχής, [backlog](docs/continuity/backlog.md), [συνεισφορά](docs/continuity/contributing.md) |

<details>
<summary><b>Δομή φακέλων</b></summary>

```
glossapi-starter-kits/
├── README.md                 ← είστε εδώ
├── docs/                     όλη η τεκμηρίωση (Markdown)
│   ├── index.md, status.md   αρχική σελίδα και κατάσταση του project
│   ├── start/                starter kits ανά προφίλ
│   ├── datasets/             κατάλογος, μοντέλα, datasheets, templates
│   ├── updates/              επικαιροποίηση: runbook, εκδόσεις, checklist
│   ├── code/                 χάρτης κώδικα, πρώτα βήματα, περιορισμοί
│   ├── linguistics/          ποιότητα κειμένου, ποικιλίες, annotation
│   ├── workflow/             κύκλος ζωής dataset, εργαλεία, άδειες
│   └── continuity/           πόροι, πρόσβαση, backlog, συνεισφορά
├── data/datasets.yaml        ο κατάλογος των datasets ως δεδομένα
├── scripts/                  παραγωγή του καταλόγου από το YAML
├── mkdocs.yml                ρυθμίσεις για προβολή ως site
└── .github/                  issue templates και έλεγχος links (CI)
```

</details>

---

## Προβολή ως site

Όλα τα αρχεία διαβάζονται απευθείας εδώ, στο GitHub. Μπορούν επίσης να χτιστούν ως site με αναζήτηση και μενού πλοήγησης:

```bash
pip install -r requirements.txt
mkdocs serve        # http://127.0.0.1:8000
```

---

## Συνεισφορά

Διορθώσεις και προσθήκες είναι ευπρόσδεκτες, με fork και pull request. Για προτάσεις νέων πηγών ή προβλήματα σε datasets, υπάρχουν έτοιμα [issue templates](https://github.com/eellak/glossapi-starter-kits/issues/new/choose). Οδηγίες: [Συνεισφορά](docs/continuity/contributing.md).

## Σύνδεσμοι

| | |
|---|---|
| 🌐 Site | [glossapi.gr](https://glossapi.gr) |
| 🤗 Datasets & μοντέλα | [huggingface.co/glossAPI](https://huggingface.co/glossAPI) |
| ⚙️ Pipeline | [github.com/eellak/glossAPI](https://github.com/eellak/glossAPI) |
| 💬 Κοινότητα | [Discord](https://discord.gg/TY69npdMwM) |
| ✉️ Email | `glossapi.team@eellak.gr` |
| 🏛️ Φορέας | [ΕΕΛΛΑΚ / GFOSS](https://eellak.gr) |

## Άδεια

Τα κείμενα αυτού του repo διατίθενται υπό **CC BY-SA 4.0** και τα scripts υπό **EUPL 1.2**, όπως και το υπόλοιπο project. Κάθε dataset έχει τη δική του άδεια, που ορίζεται από την πηγή του ([Άδειες & νομικά](docs/workflow/licensing.md)).

Το compute για την εκπαίδευση του Greek Apertus 8B προήλθε από grant του Swiss AI στο CSCS.

---

<details>
<summary><b>🇬🇧 In English</b></summary>

**GlossAPI** is an open-data project of [GFOSS (ΕΕΛΛΑΚ)](https://eellak.gr) that collects, cleans and publishes Greek text as open datasets for training and evaluating language models. It has released 47 datasets (~56.9 billion tokens) on [Hugging Face](https://huggingface.co/glossAPI), the [glossAPI](https://github.com/eellak/glossAPI) document-processing pipeline (EUPL 1.2), and the Greek Apertus 8B models.

As of December 2026 the project no longer has a funded team. This repository is its continuity guide: a catalogue of every dataset, how the data was made and how to update it, the code and its known limitations, linguistic quality guidelines, and starter kits for developers, data engineers, linguists and volunteers who want to carry the work forward. The documentation is in Greek.

</details>
