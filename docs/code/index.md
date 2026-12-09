# Κώδικας

## Το κύριο repo: `eellak/glossAPI`

[github.com/eellak/glossAPI](https://github.com/eellak/glossAPI) · άδεια **EUPL 1.2** · ενεργό από τον Ιούνιο 2023

Είναι το **pipeline επεξεργασίας εγγράφων** του project. Παίρνει έγγραφα (κυρίως PDF ακαδημαϊκών και δημόσιων φορέων) και βγάζει καθαρό, δομημένο κείμενο έτοιμο για datasets. Βιβλιοθήκη Python με επεκτάσεις σε Rust.

- **Τελευταία έκδοση**: 0.2.0 (9 Νοεμβρίου 2026). Τι άλλαξε: [CHANGELOG](https://github.com/eellak/glossAPI/blob/master/CHANGELOG.md).
- **Python** 3.11–3.14, **Rust** toolchain και C compiler για την εγκατάσταση από πηγαίο κώδικα.
- **Τεκμηρίωση**: πλήρες site MkDocs μέσα στο repo ([`docs/`](https://github.com/eellak/glossAPI/tree/master/docs)), που χτίζεται και δημοσιεύεται αυτόματα από το `master`. Αυτό το handbook **δεν** την αντιγράφει, απλώς σας λέει από πού να ξεκινήσετε.

### Τα στάδια του pipeline

Όλα περνούν από την κλάση `Corpus` (ή την εντολή `glossapi run`):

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
| `download()` | Κατεβάζει δημόσια έγγραφα από λίστα URL (με προαιρετική βοήθεια browser για πηγές που το απαιτούν) |
| `extract()` | Εξάγει κείμενο από PDF σε Markdown με PDFium και Rust. Δεν χρειάζεται GPU |
| `clean()` | Καθαρίζει και **μετρά την ποιότητα**: είναι αυτό έγκυρα ελληνικά; Σημειώνει τι χρειάζεται OCR |
| `ocr()` | Περνά από OCR **μόνο** τις σελίδες που το χρειάζονται |
| `section()` | Χωρίζει τα έγγραφα σε ενότητες |
| `annotate()` | Ταξινομεί τις ενότητες ανά τύπο (π.χ. εισαγωγή, ευρετήριο/περιεχόμενα, βιβλιογραφία) |
| `jsonl()` | Εξάγει το τελικό κείμενο για εκπαίδευση |

Κάθε εκτέλεση καταγράφεται σε ένα **ledger** (`corpus.sqlite3`). Έτσι μια διακοπτόμενη εκτέλεση μπορεί να συνεχίσει από εκεί που σταμάτησε (`glossapi run --resume RUN_ID`).

### Χάρτης φακέλων

| Φάκελος | Τι έχει |
|---|---|
| `src/glossapi/` | Ο κώδικας της βιβλιοθήκης (`corpus/` = ενορχήστρωση, `stages/` = εκτέλεση, `ledger/` = καταγραφή) |
| `rust/` | Επεκτάσεις Rust: καθαριστής, μετρικές θορύβου, επιδιόρθωση γραμματοσειρών PDF |
| `docs/` | Η τεχνική τεκμηρίωση (MkDocs) |
| `tests/` | Tests (pytest) |
| `samples/lightweight_pdf_corpus/` | Δύο PDF για γρήγορη δοκιμή χωρίς GPU |
| `dependency_setup/` | Εγκατάσταση προαιρετικών πακέτων (OCR, layout, download) ανά συσκευή |
| `cleaning_scripts/` | Scripts μαζικού καθαρισμού (row-sharded), π.χ. για το HPLT |
| `Greek_variety_classification/` | Notebooks και δεδομένα του [ταξινομητή ποικιλιών](../linguistics/varieties.md) |
| `tools/` | Εργαλεία ανάπτυξης (typing gate, εξαγωγή ταξινομητή, harness) |
| `archive/docs/` | Παλιά τεκμηρίωση, μόνο για ιστορικούς λόγους |

Αναλυτικότερος χάρτης, από ιδέα σε αρχείο κώδικα: [`docs/code_map.md`](https://github.com/eellak/glossAPI/blob/master/docs/code_map.md).

## Εξωτερικές εξαρτήσεις

| Τι | Πού | Σημείωση |
|---|---|---|
| Greek OCR toolkit | [github.com/fffoivos/greek-ocr-toolkit](https://github.com/fffoivos/greek-ocr-toolkit) | **Η μόνη υποστηριζόμενη μηχανή OCR** από την 0.2.0. Βρίσκεται σε **προσωπικό λογαριασμό** |
| Μοντέλα OCR | [huggingface.co/fffoivos/greek-ocr](https://huggingface.co/fffoivos/greek-ocr) | Προσωπικός λογαριασμός |
| Δεδομένα γραμμών OCR | [huggingface.co/datasets/fffoivos/greek-ocr-lines](https://huggingface.co/datasets/fffoivos/greek-ocr-lines) | Προσωπικός λογαριασμός |
| Docling | PyPI | Προαιρετικό, για ανάλυση διάταξης και μαθηματικά |
| PDFium | PyPI (`pypdfium2`) | Βασική εξαγωγή |

!!! warning "Κίνδυνος συνέχειας"
    Το OCR του glossAPI εξαρτάται από repo και μοντέλα σε προσωπικό λογαριασμό. Αν ο λογαριασμός διαγραφεί ή αλλάξει, το OCR σταματά να εγκαθίσταται. Βλ. [Παράδοση](../handover/index.md): πρέπει να αποφασιστεί μεταφορά ή επίσημο fork στον οργανισμό της ΕΕΛΛΑΚ.

## Άλλος κώδικας του project

Το `eellak/glossAPI` είναι το pipeline. Ο κώδικας που **συλλέγει** κάθε dataset (scrapers, κλήσεις σε API), ο κώδικας **εκπαίδευσης** των μοντέλων και ο κώδικας του **site** δεν βρίσκονται εκεί.

!!! todo "Προς συμπλήρωση από την ομάδα — ΚΡΙΣΙΜΟ"
    Συμπληρώστε τον πίνακα. Ό,τι δεν είναι σε δημόσιο repo πρέπει να ανέβει **πριν φύγει ο άνθρωπος που το έχει**.

    | Κώδικας | Repo | Δημόσιο; |
    |---|---|---|
    | Scrapers / συλλογή datasets | ; | ; |
    | Εκπαίδευση Greek Apertus 8B | ; | ; |
    | Site glossapi.gr | ; | ; |
    | Scripts του AWS playbook (OpenArchives) | ; | ; |
    | Αυτοματισμοί (cron, Actions) | ; | ; |
