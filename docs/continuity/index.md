# Συνέχεια

Ποιοι πόροι υπάρχουν, πώς αποκτά πρόσβαση όποιος θέλει να συνεχίσει, και ποια σημεία χρειάζονται προσοχή.

## Οι πόροι του project

| Πόρος | Πού |
|---|---|
| Datasets και μοντέλα | Οργανισμός [glossAPI στο Hugging Face](https://huggingface.co/glossAPI) |
| Κώδικας του pipeline | [eellak/glossAPI](https://github.com/eellak/glossAPI), στον οργανισμό `eellak` στο GitHub |
| Starter kits | [eellak/glossapi-starter-kits](https://github.com/eellak/glossapi-starter-kits) |
| Site | [glossapi.gr](https://glossapi.gr) |
| Κοινότητα | [Discord](https://discord.gg/TY69npdMwM) |
| Email | `glossapi.team@eellak.gr` |
| Backlog πηγών | [Wiki της ΕΕΛΛΑΚ](https://ellak.gr/wiki/index.php?title=%CE%9A%CE%B1%CF%84%CE%AC%CE%BB%CE%BF%CE%B3%CE%BF%CF%82_%CE%A0%CE%B7%CE%B3%CF%8E%CE%BD_%CE%95%CE%BB%CE%BB%CE%B7%CE%BD%CE%B9%CE%BA%CF%8E%CE%BD_%CE%9A%CE%B5%CE%B9%CE%BC%CE%AD%CE%BD%CF%89%CE%BD_-_GlossAPI_Backlog) |

Όλα ανήκουν στο GlossAPI ως project της [ΕΕΛΛΑΚ](https://eellak.gr), που είναι και το σημείο επαφής για οτιδήποτε αφορά πρόσβαση ή διαχείριση.

## Πώς αποκτά πρόσβαση ένας νέος

| Θέλω να… | Χρειάζομαι | Πώς |
|---|---|---|
| Διαβάσω κώδικα, datasets, τεκμηρίωση | Τίποτα | Όλα είναι δημόσια |
| Προτείνω αλλαγή στον κώδικα ή σε αυτό το repo | Λογαριασμό GitHub | Fork και pull request |
| Δημοσιεύσω dataset στον οργανισμό | Ρόλο `write` στο glossAPI στο Hugging Face | «Request to join» στη [σελίδα του οργανισμού](https://huggingface.co/glossAPI), μαζί με email στο `glossapi.team@eellak.gr` που περιγράφει τι θα κάνετε |
| Κάνω merge στο repo του κώδικα | Ρόλο maintainer | Μετά από μερικά pull requests που έγιναν δεκτά, κατόπιν πρότασης προς την ΕΕΛΛΑΚ |

## Σημεία που χρειάζονται προσοχή

Όποιος αναλάβει το project καλό είναι να ξέρει από την αρχή:

### 1. Το OCR εξαρτάται από προσωπικούς λογαριασμούς

Το Greek OCR toolkit (η μόνη μηχανή OCR του glossAPI 0.2.0), τα OCR models, τα OCR training data και το tokenizer extension του Greek Apertus φιλοξενούνται στον προσωπικό λογαριασμό `fffoivos` στο GitHub και στο Hugging Face. Είναι δημόσια, αλλά δεν ανήκουν στον οργανισμό. Το πρώτο βήμα για τη σταθερότητα του project είναι ένα **fork ή mirror στους οργανισμούς `eellak` και `glossAPI`**, και η αλλαγή των εξαρτήσεων ώστε να δείχνουν εκεί.

### 2. Ο κώδικας συλλογής δεν είναι δημοσιευμένος

Για τα περισσότερα datasets, ο κώδικας που κατέβασε το υλικό από την πηγή δεν βρίσκεται σε δημόσιο repo ([Κώδικας](../code/index.md)). Η πρώτη επικαιροποίηση κάθε dataset θα χρειαστεί νέα υλοποίηση, με βάση τη dataset card. Γι' αυτό κάθε νέα δουλειά πρέπει να αφήνει πίσω της δημοσιευμένο κώδικα και [datasheet](../datasets/datasheets/index.md).

### 3. Οι άδειες χρειάζονται ευθυγράμμιση

Σε πολλά datasets, η άδεια της dataset card και η άδεια του site διαφέρουν ([Άδειες & νομικά](../workflow/licensing.md)).

### 4. Οι dataset cards δεν έχουν εκδόσεις

Δεν υπάρχουν tags ή changelog. Η πρώτη επικαιροποίηση κάθε dataset πρέπει να ξεκινά με tag στην τρέχουσα κατάσταση ([Εκδόσεις & changelog](../updates/versioning.md)).

### 5. Το site δεν ευρετηριάζεται

Η αρχική σελίδα του glossapi.gr έχει `noindex, nofollow` ([Εργαλεία & συμβάσεις](../workflow/tools.md)).

## Καλές πρακτικές για όποιον συνεχίσει

- Κάθε πόρος του project να έχει **τουλάχιστον δύο διαχειριστές** από την ΕΕΛΛΑΚ, ποτέ μόνο έναν άνθρωπο.
- Credentials, tokens και κλειδιά να φυλάσσονται στον password manager του οργανισμού, **ποτέ** σε repo ή σε αυτή την τεκμηρίωση.
- Για αυτοματισμούς (π.χ. προγραμματισμένη επικαιροποίηση), tokens του οργανισμού και όχι προσωπικά.
- Ό,τι δημιουργείται σε προσωπικό λογαριασμό (dataset, μοντέλο, repo) να μεταφέρεται στον οργανισμό πριν από τη δημοσίευση.
