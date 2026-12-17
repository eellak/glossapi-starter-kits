# Μοντέλα

Το GlossAPI έχει δημοσιεύσει τρία μοντέλα στο [Hugging Face](https://huggingface.co/glossAPI). Η κύρια αποστολή του project είναι τα δεδομένα· τα μοντέλα δείχνουν ότι τα δεδομένα χρησιμεύουν και αποτελούν βάση για περαιτέρω δουλειά.

| Μοντέλο | Τι κάνει | Base model | Άδεια |
|---|---|---|---|
| [Kategoriopoiitis_Ellinikon_Poikilion](https://huggingface.co/glossAPI/Kategoriopoiitis_Ellinikon_Poikilion) | Classifier ποικιλιών της ελληνικής | `nlpaueb/bert-base-greek-uncased-v1` (GreekBERT) | EUPL 1.1 |
| [apertus-8b-greek-cpt](https://huggingface.co/glossAPI/apertus-8b-greek-cpt) | Continued pretraining στα ελληνικά | `swiss-ai/Apertus-8B-2509` | Apache 2.0 |
| [greek-apertus-8b-instruct](https://huggingface.co/glossAPI/greek-apertus-8b-instruct) | Instruct μοντέλο (v0.5 preview) | `glossAPI/apertus-8b-greek-cpt` | Apache 2.0 |

## Greek Apertus 8B

Ελληνική προσαρμογή του ανοιχτού μοντέλου [Apertus 8B](https://huggingface.co/swiss-ai/Apertus-8B-2509). Το compute προήλθε από grant του Swiss AI στο CSCS. Και τα δύο μοντέλα είναι gated: για πρόσβαση, ο χρήστης δέχεται να μοιραστεί στοιχεία επικοινωνίας.

```mermaid
flowchart LR
    A[swiss-ai/Apertus-8B-2509] -->|continued pretraining| B[apertus-8b-greek-cpt]
    B -->|SFT: γενικά instructions| C[stage 1]
    C -->|SFT: ελληνικά μαθηματικά + συνομιλία| D[greek-apertus-8b-instruct]
    D1[(apertus-8b-greek-cpt-modern-greek-train)] -.-> B
    D2[(greek-apertus-sft-data)] -.-> C
    D3[(greek-apertus-post-training-data)] -.-> D
```

### Continued pretraining

- **76,685 δισ. tokens**, με mix **79% νέα ελληνικά, 20% replay σε άλλες γλώσσες, 1% παλαιότερα ελληνικά**.
- Το **vocabulary επεκτάθηκε σε 148.992 tokens**. Το tokenizer extension φιλοξενείται στον λογαριασμό `fffoivos` στο Hugging Face.
- 18 checkpoints και δύο checkpoint averages. Το branch `main` είναι το τελευταίο checkpoint. Το προτεινόμενο checkpoint είναι το `base-avg30B-50B`, με GreekMMLU 56,78%.
- Training data: [apertus-8b-greek-cpt-modern-greek-train](https://huggingface.co/datasets/glossAPI/apertus-8b-greek-cpt-modern-greek-train) (49,6 εκατ. γραμμές).

### Instruct μοντέλο

Τρία στάδια SFT πάνω στο CPT μοντέλο:

1. Γενικό instruction tuning ([greek-apertus-sft-data](https://huggingface.co/datasets/glossAPI/greek-apertus-sft-data)).
2. Ελληνικά μαθηματικά (`recipe3` στο [greek-apertus-post-training-data](https://huggingface.co/datasets/glossAPI/greek-apertus-post-training-data)).
3. Ελληνική συνομιλία (`stage3-sft-chat-P` στο ίδιο dataset).

Αποτελέσματα, όπως τα αναφέρει η model card (accuracy %):

| Μοντέλο | GreekMMLU | Greek IFEval | Greek GSM8K |
|---|---|---|---|
| **Greek Apertus Instruct** | **70,52** | 65,80 | 59,67 |
| Greek Apertus stage 1 | 69,95 | **67,28** | 54,21 |
| Krikri 1.0 | 67,94 | 63,77 | 71,72 |
| Krikri 1.5 | 67,69 | 54,90 | **73,01** |
| Apertus Instruct | 66,50 | 54,90 | 56,18 |

Το μοντέλο ξεπερνά το αρχικό Apertus Instruct και στους τρεις δείκτες, και τα μοντέλα Krikri στο GreekMMLU και στο Greek IFEval. Υστερεί όμως σημαντικά από τα Krikri στα μαθηματικά (Greek GSM8K). Αυτό είναι το προφανές επόμενο βήμα βελτίωσης.

> [!NOTE]
> Ο κώδικας εκπαίδευσης, τα hyperparameters και το framework εκπαίδευσης δεν έχουν δημοσιευτεί. Οι model cards περιέχουν μόνο παραδείγματα inference (Transformers, vLLM, SGLang). Όποιος θέλει να εκπαιδεύσει περαιτέρω τα μοντέλα ξεκινά από τα δημοσιευμένα checkpoints και datasets.

## Classifier ποικιλιών

Fine-tuned GreekBERT, με δύο linear layers των 256 νευρώνων στην κεφαλή, που κατατάσσει ένα απόσπασμα σε τέσσερις κατηγορίες:

| Label | Κατηγορία |
|---|---|
| 0 | αρχαία / προμεσαιωνική |
| 1 | ΚΝΕ (Κοινή Νεοελληνική) |
| 2 | δημοτική |
| 3 | καθαρεύουσα |

- **Training data**: 5.020 αποσπάσματα με annotation από ομάδα γλωσσολόγων. Τα κείμενα προέρχονται από Project Gutenberg, Europarl, Wiki, HNC, Βίβλο, GlobalVoices και ParaCrawl.
- **Αποτέλεσμα**: ~94% accuracy μετά από ένα epoch.
- Κώδικας, notebooks και δεδομένα: φάκελος [`Greek_variety_classification/`](https://github.com/eellak/glossAPI/tree/master/Greek_variety_classification) στο repo του κώδικα. Εκεί υπάρχει και δεύτερος, δυαδικός classifier («αρχαία ή όχι»).
- Σχετικό dataset: [95k_deigma_ellinikis](https://huggingface.co/datasets/glossAPI/95k_deigma_ellinikis).

> [!TIP]
> Το παράδειγμα χρήσης της model card φορτώνει το μοντέλο με `AutoModel`, που επιστρέφει μόνο τον encoder χωρίς την κεφαλή ταξινόμησης. Για προβλέψεις χρειάζεται η κεφαλή, όπως ορίζεται στα notebooks του repo.

Περισσότερα για τις ποικιλίες: [Ποικιλίες της ελληνικής](../linguistics/varieties.md).
