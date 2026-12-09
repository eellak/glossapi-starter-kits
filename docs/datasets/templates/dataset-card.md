# Template κάρτας dataset (Hugging Face)

Κοινή δομή για το `README.md` κάθε dataset στο Hugging Face. Βασίζεται σε ό,τι ήδη κάνουν καλά οι νεότερες κάρτες του GlossAPI και προσθέτει δύο ενότητες που έλειπαν: **Προέλευση & επικαιροποίηση** και **Changelog**.

Η κάρτα γράφεται στα **αγγλικά**, με προαιρετική ελληνική περίληψη στην αρχή, ώστε να τη διαβάζει και το διεθνές κοινό του HF.

Αντιγράψτε το παρακάτω και αντικαταστήστε ό,τι είναι σε `<...>`.

````markdown
---
license: <cc-by-4.0 | cc-by-sa-4.0 | cc-by-nc-sa-4.0 | other | ...>
license_name: <μόνο αν license: other — σύντομο όνομα>
license_link: <μόνο αν license: other — URL όρων της πηγής>
language:
  - el
pretty_name: <Τίτλος>
size_categories:
  - <π.χ. 100K<n<1M>
task_categories:
  - text-generation
tags:
  - greek
  - glossapi
---

# <Τίτλος>

> **Ελληνικά:** <Μία-δύο προτάσεις για το τι περιέχει.>

## Dataset Info
<Τι είναι η πηγή, τι περιέχει το dataset, χρονική κάλυψη.>

## Dataset Structure
| Field | Type | Description |
|---|---|---|
| `id` | string | <κλειδί μοναδικότητας και τι είναι> |
| `text` | string | <κείμενο σε Markdown / plain> |
| ... | | |

## Statistics
- Rows: <...>
- Size on disk: <...> (Parquet, zstd)
- Tokens: <...> (GreekBERT tokenizer `nlpaueb/bert-base-greek-uncased-v1`)
- Coverage: <από–έως>

## Provenance & Updates
- Source: <URL πηγής>, accessed <ημερομηνία>
- Collection code: <link σε δημόσιο repo + commit/tag>
- Processing: <σύντομα: εξαγωγή, καθαρισμός, OCR, φίλτρα, dedup>
- Recipe: <link στη συνταγή του handbook>
- Update policy: <π.χ. "incremental, roughly every 3–6 months" / "static corpus">

## Known Limitations
- <π.χ. λείπουν έτη, πίνακες χάνουν δομή, OCR θόρυβος>

## License
<Μία πρόταση για το τι επιτρέπεται, και link στους όρους της πηγής αν είναι `other`.>

## Changelog
### v<ΕΕΕΕ.ΜΜ>
- <τι προστέθηκε / διορθώθηκε / άλλαξε / απέτυχε>

## Contact
glossapi.team@eellak.gr — part of [GlossAPI](https://glossapi.gr), a project of [ΕΕΛΛΑΚ / GFOSS](https://eellak.gr).
````

## Σημειώσεις

- **Το `license:` στο YAML είναι αυτό που βλέπουν τα εργαλεία** (φίλτρα αναζήτησης του HF, scripts που φτιάχνουν μείγματα εκπαίδευσης). Αν λείπει, το dataset μπορεί να αποκλειστεί αυτόματα από χρήσεις που θα επιτρέπονταν.
- **Τα στατιστικά πρέπει να συμφωνούν μεταξύ τους.** Μια κάρτα που δίνει δύο διαφορετικά μεγέθη για τον ίδιο όγκο δεδομένων κάνει τον χρήστη να αμφιβάλλει για όλα τα υπόλοιπα.
