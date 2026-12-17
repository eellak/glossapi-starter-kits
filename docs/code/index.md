# Κώδικας

## Το κύριο repo: `eellak/glossAPI`

[github.com/eellak/glossAPI](https://github.com/eellak/glossAPI) · άδεια **EUPL 1.2** · ενεργό από τον Ιούνιο 2023

Είναι το **pipeline επεξεργασίας εγγράφων** του project. Παίρνει έγγραφα, κυρίως PDF ακαδημαϊκών και δημόσιων φορέων, και βγάζει καθαρό, δομημένο κείμενο, έτοιμο για datasets. Είναι βιβλιοθήκη Python με Rust extensions.

- **Τελευταία έκδοση**: 0.2.0 (9 Νοεμβρίου 2026). Αλλαγές: [CHANGELOG](https://github.com/eellak/glossAPI/blob/master/CHANGELOG.md).
- **Απαιτήσεις**: Python 3.11–3.14, Rust toolchain και C compiler για εγκατάσταση από τον πηγαίο κώδικα.
- **Τεκμηρίωση**: πλήρες site MkDocs μέσα στο repo ([`docs/`](https://github.com/eellak/glossAPI/tree/master/docs)), που χτίζεται και δημοσιεύεται αυτόματα από το `master`. Αυτά τα starter kits δεν την αντιγράφουν· δείχνουν από πού να ξεκινήσετε.

### Τα στάδια του pipeline

Όλα περνούν από την κλάση `Corpus` ή την εντολή `glossapi run`:

```mermaid
flowchart LR
    D[download] --> E[extract]
    E --> C[clean]
    C -->|σελίδες χαμηλής ποιότητας| O[ocr]
    C --> S[section]
    O --> S
    S --> A[annotate]
    A --> X[export<br/>JSONL]
```

| Στάδιο | Τι κάνει |
|---|---|
| `download()` | Κατεβάζει δημόσια έγγραφα από λίστα URL, με προαιρετική χρήση browser για πηγές που το απαιτούν |
| `extract()` | Εξάγει κείμενο από PDF σε Markdown, με PDFium και Rust. Δεν χρειάζεται GPU |
| `clean()` | Καθαρίζει και **μετρά την ποιότητα**: είναι αυτό έγκυρα ελληνικά; Σημειώνει ποιες σελίδες χρειάζονται OCR |
| `ocr()` | Περνά από OCR **μόνο** τις σελίδες που το χρειάζονται |
| `section()` | Χωρίζει τα έγγραφα σε ενότητες |
| `annotate()` | Ταξινομεί τις ενότητες ανά τύπο (π.χ. εισαγωγή, ευρετήριο, βιβλιογραφία) |
| `jsonl()` | Εξάγει το τελικό κείμενο για training |

Κάθε εκτέλεση καταγράφεται σε ένα **ledger** (`corpus.sqlite3`). Έτσι μια εκτέλεση που διακόπηκε συνεχίζει από εκεί που σταμάτησε (`glossapi run --resume RUN_ID`).

### Δομή του repo

| Φάκελος | Περιεχόμενο |
|---|---|
| `src/glossapi/` | Ο κώδικας της βιβλιοθήκης: `corpus/` (orchestration), `stages/` (εκτέλεση), `ledger/` (καταγραφή) |
| `rust/` | Rust extensions: cleaner, μετρικές θορύβου, επιδιόρθωση γραμματοσειρών PDF |
| `docs/` | Η τεχνική τεκμηρίωση (MkDocs) |
| `tests/` | Tests (pytest) |
| `samples/lightweight_pdf_corpus/` | Δύο PDF για γρήγορη δοκιμή χωρίς GPU |
| `dependency_setup/` | Εγκατάσταση των προαιρετικών εξαρτήσεων (OCR, layout, download) ανά συσκευή |
| `cleaning_scripts/` | Scripts για μαζικό, row-sharded καθαρισμό, π.χ. του HPLT |
| `Greek_variety_classification/` | Notebooks και δεδομένα του [classifier ποικιλιών](../linguistics/varieties.md) |
| `tools/` | Εργαλεία ανάπτυξης (typing gate, εξαγωγή classifier, harness) |
| `archive/docs/` | Παλιά τεκμηρίωση, μόνο για ιστορικούς λόγους |

Πιο αναλυτικός χάρτης, από κάθε ιδέα στο αντίστοιχο αρχείο: [`docs/code_map.md`](https://github.com/eellak/glossAPI/blob/master/docs/code_map.md).

## Εξωτερικές εξαρτήσεις

| Εξάρτηση | Πού | Σημείωση |
|---|---|---|
| Greek OCR toolkit | [github.com/fffoivos/greek-ocr-toolkit](https://github.com/fffoivos/greek-ocr-toolkit) | Η **μόνη υποστηριζόμενη μηχανή OCR** από την 0.2.0. Βρίσκεται σε **προσωπικό λογαριασμό** |
| OCR models | [huggingface.co/fffoivos/greek-ocr](https://huggingface.co/fffoivos/greek-ocr) | Προσωπικός λογαριασμός |
| OCR training data | [huggingface.co/datasets/fffoivos/greek-ocr-lines](https://huggingface.co/datasets/fffoivos/greek-ocr-lines) | Προσωπικός λογαριασμός |
| Docling | PyPI | Προαιρετικό, για layout analysis και μαθηματικά |
| PDFium | PyPI (`pypdfium2`) | Βασική εξαγωγή κειμένου |

> [!WARNING]
> Το OCR του glossAPI εξαρτάται από repo και μοντέλα σε προσωπικό λογαριασμό. Αν ο λογαριασμός αλλάξει ή διαγραφεί, το OCR σταματά να εγκαθίσταται. Όποιος αναλάβει τη συντήρηση καλό είναι να κάνει fork στον οργανισμό. Βλ. [Πόροι & πρόσβαση](../resources/index.md).

## Κώδικας εκτός του κύριου repo

Το `eellak/glossAPI` περιέχει το pipeline επεξεργασίας. Δεν περιέχει:

- τον **κώδικα συλλογής** των περισσότερων datasets (scrapers, κλήσεις σε APIs),
- τον **κώδικα εκπαίδευσης** των μοντέλων Greek Apertus,
- τον κώδικα του **site** glossapi.gr,
- τα scripts της διαδικασίας στο AWS που χρησιμοποιήθηκε για το OpenArchives (περιγράφεται στο `archive/docs/aws_job_distribution.md`).

Αυτός ο κώδικας δεν έχει δημοσιευτεί. Όποιος επικαιροποιήσει ή ξαναφτιάξει ένα dataset θα γράψει νέο κώδικα συλλογής, με βάση τη dataset card και τα [datasheets](../datasets/datasheets/index.md), και καλό είναι να τον δημοσιεύσει σε repo του οργανισμού.
