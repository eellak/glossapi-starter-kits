# Μοντέλα

Το GlossAPI έχει δημοσιεύσει τρία μοντέλα στο [Hugging Face](https://huggingface.co/glossAPI). Η κύρια αποστολή του project είναι τα δεδομένα· τα μοντέλα δείχνουν ότι τα δεδομένα χρησιμεύουν και αποτελούν βάση για συνέχεια.

| Μοντέλο | Τι κάνει | Βάση | Άδεια | Τελ. αλλαγή |
|---|---|---|---|---|
| [Kategoriopoiitis_Ellinikon_Poikilion](https://huggingface.co/glossAPI/Kategoriopoiitis_Ellinikon_Poikilion) | Ταξινόμηση κειμένου σε ποικιλίες της ελληνικής | `nlpaueb/bert-base-greek-uncased-v1` | EUPL 1.1 | 2025-01 |
| [apertus-8b-greek-cpt](https://huggingface.co/glossAPI/apertus-8b-greek-cpt) | Συνεχιζόμενη προεκπαίδευση (CPT) στα ελληνικά | `swiss-ai/Apertus-8B-2509` | Apache 2.0 | 2026-10 |
| [greek-apertus-8b-instruct](https://huggingface.co/glossAPI/greek-apertus-8b-instruct) | Instruct εκδοχή του παραπάνω | `glossAPI/apertus-8b-greek-cpt` | Apache 2.0 | 2026-10 |

## Ταξινομητής ποικιλιών

Fine-tuned GreekBERT που κατατάσσει ένα απόσπασμα σε μία από τέσσερις κατηγορίες: **αρχαία/προμεσαιωνική**, **κνε/λογοτεχνικό**, **δημοτική**, **καθαρεύουσα**. Υπάρχει και δεύτερος, δυαδικός ταξινομητής «αρχαία ή όχι».

- Κώδικας εκπαίδευσης και δεδομένα: φάκελος [`Greek_variety_classification/`](https://github.com/eellak/glossAPI/tree/master/Greek_variety_classification) στο repo του κώδικα (notebooks, CSV εκπαίδευσης, μοντέλα σε zip).
- Σχετικό dataset: [95k_deigma_ellinikis](https://huggingface.co/datasets/glossAPI/95k_deigma_ellinikis).
- Γλωσσολογικό υπόβαθρο: [Ποικιλίες της ελληνικής](../linguistics/varieties.md).

## Greek Apertus 8B

Ελληνική προσαρμογή του ανοιχτού μοντέλου Apertus 8B. Η εκπαίδευση έγινε σε στάδια, και για καθένα υπάρχει δημοσιευμένο dataset:

```mermaid
flowchart LR
    A[swiss-ai/Apertus-8B-2509] -->|CPT σε νεοελληνικά + HPLT| B[apertus-8b-greek-cpt]
    B -->|SFT 1ου σταδίου| C[SFT]
    C -->|SFT 2ου σταδίου, chat SFT, preference pairs| D[greek-apertus-8b-instruct]
    D1[(apertus-8b-greek-cpt-modern-greek-train)] -.-> B
    D2[(greek-apertus-sft-data)] -.-> C
    D3[(greek-apertus-post-training-data)] -.-> D
```

Η συλλογή στο HF περιγράφει τέσσερα στοιχεία: συνεχιζόμενη προεκπαίδευση, γενικό instruction tuning, ελληνικά μαθηματικά και conversation tuning.

!!! todo "Προς συμπλήρωση από την ομάδα"
    - Πού είναι ο κώδικας εκπαίδευσης (configs, scripts, framework);
    - Σε ποιο υλικό εκπαιδεύτηκε (GPU, ώρες) και ποιος το παρείχε; Είναι ακόμη διαθέσιμο;
    - Ποια αξιολόγηση έγινε (benchmarks, αποτελέσματα); Πού είναι τα αποτελέσματα;
    - Υπάρχουν ενδιάμεσα checkpoints που αξίζει να κρατηθούν; Πού βρίσκονται;
    - Ποιο ήταν το επόμενο βήμα που σχεδιάζατε;
    - Τα scripts του `cleaning_scripts/` (row-sharded καθαρισμός HPLT) χρησιμοποιήθηκαν για τα δεδομένα CPT; Επιβεβαιώστε.
