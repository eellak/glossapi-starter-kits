# Datasets

Τα datasets είναι το κύριο αποτέλεσμα του GlossAPI. Βρίσκονται στον οργανισμό [glossAPI στο Hugging Face](https://huggingface.co/glossAPI) και είναι όλα δημόσια. Τα περισσότερα είναι gated με αυτόματη έγκριση: ο χρήστης δίνει στοιχεία επικοινωνίας και αποκτά αμέσως πρόσβαση.

| Σελίδα | Τι περιέχει | Για ποιον |
|---|---|---|
| [Κατάλογος](catalog.md) | Όλα τα datasets σε έναν πίνακα: πηγή, άδεια, μέγεθος, tokens, τύπος πηγής | Για όλους· το πρώτο που κοιτάτε |
| [Μοντέλα](models.md) | Τα μοντέλα του project και με ποια δεδομένα εκπαιδεύτηκαν | Όσους εκπαιδεύουν ή αξιολογούν μοντέλα |
| [Datasheets](datasheets/index.md) | Πλήρης τεκμηρίωση ανά dataset: πώς φτιάχτηκε και πώς ξαναφτιάχνεται | Όσους θα το επικαιροποιήσουν ή θα το διορθώσουν |
| [Templates](templates/dataset-card.md) | Πρότυπα για dataset card και datasheet | Όσους δημοσιεύουν νέο dataset |

## Με μια ματιά

- **47 σώματα κειμένων** στο χρονολόγιο του [glossapi.gr](https://glossapi.gr), περίπου **56,9 δισ. tokens**.
- Επιπλέον **3 σύνολα training data** για το μοντέλο Greek Apertus 8B. Σύνολο: 50 datasets στο Hugging Face.
- Μία πηγή κυριαρχεί: η **Διαύγεια** δίνει περίπου το 65% των tokens. Ακολουθούν το **OpenArchives.gr** (~7,9 δισ.) και οι **διδακτορικές διατριβές** (~5,3 δισ.).
- Θεματικά: δημόσια διοίκηση και νομοθεσία, ακαδημαϊκά αποθετήρια, εκπαίδευση, λογοτεχνία και κλασικά κείμενα, Τύπος, οργανισμοί της κοινωνίας των πολιτών, λεξικά.

## Η μορφή ενός dataset του GlossAPI

Δεν έχουν όλα το ίδιο σχήμα, αλλά τα νεότερα ακολουθούν περίπου το ίδιο μοτίβο:

- **Μορφή**: Parquet, συχνά με συμπίεση zstd, ένα split `train`.
- **Κείμενο**: Markdown ή απλό κείμενο, σε στήλη όπως `text`, `markdown_text` ή `content`.
- **Metadata**: τίτλος, ημερομηνία, URL πηγής, και συχνά στοιχεία επεξεργασίας, π.χ. πόσες σελίδες πέρασαν από OCR ή το `sha256` του αρχικού αρχείου.
- **Dataset card** (το README στο Hugging Face): περιγραφή, στατιστικά, άδεια, επικοινωνία (`glossapi.team@eellak.gr`). Τα tokens μετριούνται συνήθως με τον tokenizer του GreekBERT (`nlpaueb/bert-base-greek-uncased-v1`).

> [!NOTE]
> Οι dataset cards περιγράφουν καλά **τι** περιέχει κάθε dataset, αλλά συνήθως όχι **με ποιον κώδικα** φτιάχτηκε ούτε **πώς** ενημερώνεται. Γι' αυτό υπάρχουν τα [datasheets](datasheets/index.md) και τα [templates](templates/dataset-card.md) για τις επόμενες δημοσιεύσεις.

## Φόρτωση ενός dataset

```python
from datasets import load_dataset

ds = load_dataset("glossAPI/Wikisource_Greek_texts", split="train")
print(ds)
print(ds[0])
```

Για τα gated datasets, πρώτα αποδεχτείτε τους όρους στη σελίδα του dataset και συνδεθείτε με `huggingface-cli login`. Για πολύ μεγάλα datasets (π.χ. Διαύγεια), χρησιμοποιήστε `streaming=True`.

## Ο κατάλογος ως δεδομένα

Ο κατάλογος παράγεται από το αρχείο [`data/datasets.yaml`](https://github.com/eellak/glossapi-starter-kits/blob/main/data/datasets.yaml) αυτού του repo. Όταν προστίθεται ή ενημερώνεται ένα dataset, αλλάζει **μόνο** αυτό το αρχείο, και η σελίδα του καταλόγου ξαναχτίζεται αυτόματα.
