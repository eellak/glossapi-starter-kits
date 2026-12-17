# Template: dataset card (Hugging Face)

Κοινή δομή για το `README.md` κάθε dataset στο Hugging Face. Βασίζεται σε ό,τι ήδη κάνουν καλά οι νεότερες dataset cards του GlossAPI, και προσθέτει δύο ενότητες που έλειπαν: **Provenance & Updates** και **Changelog**.

Η dataset card γράφεται στα **αγγλικά**, με προαιρετική ελληνική περίληψη στην αρχή, ώστε να τη διαβάζει και το διεθνές κοινό του Hugging Face.

Αντιγράψτε το παρακάτω και αντικαταστήστε ό,τι είναι μέσα σε `<...>`.

````markdown
---
license: <cc-by-4.0 | cc-by-sa-4.0 | cc-by-nc-sa-4.0 | other | ...>
license_name: <μόνο αν license: other: σύντομο όνομα>
license_link: <μόνο αν license: other: URL των όρων της πηγής>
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
| `id` | string | <κλειδί μοναδικότητας> |
| `text` | string | <κείμενο σε Markdown ή απλό κείμενο> |

## Statistics
- Rows: <...>
- Size on disk: <...> (Parquet, zstd)
- Tokens: <...> (GreekBERT tokenizer, `nlpaueb/bert-base-greek-uncased-v1`)
- Coverage: <από–έως>

## Provenance & Updates
- Source: <URL πηγής>, accessed <ημερομηνία>
- Collection code: <link σε δημόσιο repo + commit/tag>
- Processing: <εξαγωγή, καθαρισμός, OCR, φίλτρα, deduplication>
- Datasheet: <link στο datasheet στο repo glossapi-starter-kits>
- Update policy: <π.χ. "incremental, every 3–6 months" ή "static corpus">

## Known Limitations
- <π.χ. λείπουν έτη, οι πίνακες χάνουν τη δομή τους, θόρυβος από OCR>

## License
<Μία πρόταση για το τι επιτρέπεται, και link στους όρους της πηγής αν η άδεια είναι `other`.>

## Changelog
### v<ΕΕΕΕ.ΜΜ>
- <τι προστέθηκε / διορθώθηκε / άλλαξε / απέτυχε>

## Contact
glossapi.team@eellak.gr — part of [GlossAPI](https://glossapi.gr), a project of [ΕΕΛΛΑΚ / GFOSS](https://eellak.gr).
````

## Δύο σημεία προσοχής

- **Το `license:` του YAML header είναι αυτό που διαβάζουν τα εργαλεία**: τα φίλτρα αναζήτησης του Hugging Face και τα scripts που φτιάχνουν training mixes. Αν λείπει, το dataset μπορεί να αποκλειστεί αυτόματα από χρήσεις που κανονικά θα επιτρέπονταν.
- **Τα στατιστικά πρέπει να συμφωνούν μεταξύ τους.** Μια dataset card με δύο διαφορετικά μεγέθη για τα ίδια δεδομένα κάνει τον χρήστη να αμφιβάλλει και για όλα τα υπόλοιπα.
