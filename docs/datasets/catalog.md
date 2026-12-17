<!-- Παράγεται αυτόματα από το data/datasets.yaml (scripts/build_catalog.py). Μην το αλλάζετε με το χέρι. -->
# Κατάλογος datasets

Ο οργανισμός [glossAPI στο Hugging Face](https://huggingface.co/glossAPI) έχει **50 datasets**: 47 σώματα κειμένων, με περίπου **56,9 δισ. tokens** συνολικά, και 3 σύνολα training data για το μοντέλο Greek Apertus 8B.

Στοιχεία: Δεκέμβριος 2026, από το Hugging Face και το [glossapi.gr](https://glossapi.gr).

## Πώς διαβάζεται ο πίνακας

- **Άδεια**: `dataset card στο HF` / `glossapi.gr`.
- **Τύπος πηγής**: _ενεργή πηγή_ (νέο υλικό κάθε μέρα ή εβδομάδα) · _αυξάνεται περιοδικά_ (αποθετήρια, περιοδικά) · _στατικό_ (κλειστό σύνολο κειμένων) · _παράγωγο_ (training data). Ο τύπος ορίζει πόσο συχνά αξίζει [επικαιροποίηση](../updates/index.md).
- **Τελ. αλλαγή**: το τελευταίο commit στο repo του dataset στο Hugging Face.

> [!WARNING]
> Σε **29 από τα 47** σώματα κειμένων (σήμα ⚠️), η άδεια της dataset card και η άδεια του site δεν συμφωνούν, ή η μία είναι ασαφής (π.χ. σκέτο «CC»). Πριν χρησιμοποιήσετε ένα τέτοιο dataset, ελέγξτε τους όρους της αρχικής πηγής. Λεπτομέρειες: [Άδειες & νομικά](../workflow/licensing.md).

## Δημόσια διοίκηση, νομοθεσία, πολιτική

9 datasets · 38 δισ. tokens

| Dataset | Περιεχόμενο | Άδεια (HF / site) | Μέγεθος | Tokens | Τύπος πηγής | Τελ. αλλαγή |
|---|---|---|---|---|---|---|
| [diavgeia](https://huggingface.co/datasets/glossAPI/diavgeia) · [datasheet](datasheets/diavgeia.md) | Διαύγεια — αποφάσεις του δημόσιου τομέα | `cc-by-4.0` / `CC BY 4.0` | 160 GB | 36,8 δισ. | ενεργή πηγή | 2026-12-04 |
| [eurlex-greek-legislation](https://huggingface.co/datasets/glossAPI/eurlex-greek-legislation) | Ευρωπαϊκή νομοθεσία (EUR-Lex) | `eupl-1.2` / `CC` ⚠️ | 2.21 GB | 604 εκ. | ενεργή πηγή | 2026-07-21 |
| [ellinika_dedomena_europaikou_koinovouliou](https://huggingface.co/datasets/glossAPI/ellinika_dedomena_europaikou_koinovouliou) | Ελληνικά έγγραφα του Ευρωπαϊκού Κοινοβουλίου | `cc-by-sa-4.0` / `CC` ⚠️ | 1.09 GB | 273 εκ. | ενεργή πηγή | 2026-07-21 |
| [OpenGov_Deliberations](https://huggingface.co/datasets/glossAPI/OpenGov_Deliberations) | Δημόσιες διαβουλεύσεις opengov.gr | `cc-by-4.0` / `CC BY 4.0` | — | 137,3 εκ. | ενεργή πηγή | 2026-10-12 |
| [hellenic-parliament-legislative-work](https://huggingface.co/datasets/glossAPI/hellenic-parliament-legislative-work) | Νομοθετικό έργο της Βουλής | `other` / `CC` ⚠️ | 39.4 MB | 70 εκ. | ενεργή πηγή | 2026-07-21 |
| [greek-political-parties](https://huggingface.co/datasets/glossAPI/greek-political-parties) | Ιστότοποι ελληνικών πολιτικών κομμάτων | _καμία_ / `CC` ⚠️ | 240 MB | 52,5 εκ. | ενεργή πηγή | 2026-11-09 |
| [Bank_of_Greece](https://huggingface.co/datasets/glossAPI/Bank_of_Greece) | Δημοσιεύσεις Τράπεζας της Ελλάδος (1997–2026) | `other` / `other` | — | 32,8 εκ. | ενεργή πηγή | 2026-11-24 |
| [OpenCouncil](https://huggingface.co/datasets/glossAPI/OpenCouncil) | OpenCouncil — δημοτικά συμβούλια | `other` / `other` | 74.2 MB | 11 εκ. | ενεργή πηγή | 2026-07-21 |
| [mitos](https://huggingface.co/datasets/glossAPI/mitos) | Μίτος — Εθνικό Μητρώο Διοικητικών Διαδικασιών | `cc-by-sa-4.0` / `cc-by-sa-4.0` | 18.3 MB | 9 εκ. | ενεργή πηγή | 2026-07-28 |

## Ακαδημαϊκά αποθετήρια και περιοδικά

13 datasets · 16,9 δισ. tokens

| Dataset | Περιεχόμενο | Άδεια (HF / site) | Μέγεθος | Tokens | Τύπος πηγής | Τελ. αλλαγή |
|---|---|---|---|---|---|---|
| [openarchives.gr](https://huggingface.co/datasets/glossAPI/openarchives.gr) | OpenArchives.gr | _καμία_ / `other` ⚠️ | 93 GB | 7,9 δισ. | αυξάνεται περιοδικά | 2026-07-21 |
| [Greek_PhD_Theses_Corpus](https://huggingface.co/datasets/glossAPI/Greek_PhD_Theses_Corpus) | Ελληνικές διδακτορικές διατριβές (1975–2025) | `cc-by-nc-sa-4.0` / `CC` ⚠️ | 7.02 GB | 5,3 δισ. | αυξάνεται περιοδικά | 2026-07-21 |
| [Apothetirio_Pergamos](https://huggingface.co/datasets/glossAPI/Apothetirio_Pergamos) | Πέργαμος — εργασίες ελληνικών πανεπιστημίων | `cc-by-nc-4.0` / `CC` ⚠️ | 5.3 GB | 819 εκ. | αυξάνεται περιοδικά | 2026-07-23 |
| [psepheda](https://huggingface.co/datasets/glossAPI/psepheda) | Ψηφίδα — Πανεπιστήμιο Μακεδονίας | `cc-by-nc-nd-4.0` / `CC BY-NC-ND 4.0` | 2.01 GB | 769 εκ. | αυξάνεται περιοδικά | 2026-07-21 |
| [libduth](https://huggingface.co/datasets/glossAPI/libduth) | Ιδρυματικό αποθετήριο ΔΠΘ | `cc-by-nc-nd-4.0` / `CC BY-NC-ND 4.0` | 1.4 GB | 716 εκ. | αυξάνεται περιοδικά | 2026-07-21 |
| [pandemos](https://huggingface.co/datasets/glossAPI/pandemos) | Πάνδημος — Πάντειο Πανεπιστήμιο | `cc-by-nc-nd-4.0` / `CC BY-NC 4.0` ⚠️ | 1.58 GB | 697 εκ. | αυξάνεται περιοδικά | 2026-11-02 |
| [elocus](https://huggingface.co/datasets/glossAPI/elocus) | E-Locus — Πανεπιστήμιο Κρήτης | `cc-by-nc-sa-4.0` / `CC BY-NC-SA 4.0` | 1.44 GB | 568 εκ. | αυξάνεται περιοδικά | 2026-07-21 |
| [archetai](https://huggingface.co/datasets/glossAPI/archetai) | Archetai | `cc-by-4.0` / `CC BY 4.0` | 147 MB | 97 εκ. | αυξάνεται περιοδικά | 2026-07-21 |
| [pasithee](https://huggingface.co/datasets/glossAPI/pasithee) | Πασιθέη — Πανεπιστήμιο Πατρών | `other` / `other` | — | 15,4 εκ. | αυξάνεται περιοδικά | 2026-10-02 |
| [new-sociology](https://huggingface.co/datasets/glossAPI/new-sociology) | Νέα Κοινωνιολογία | `cc-by-nc-nd-4.0` / `CC BY 4.0` ⚠️ | 14.5 MB | 6 εκ. | αυξάνεται περιοδικά | 2026-07-21 |
| [artos-zois](https://huggingface.co/datasets/glossAPI/artos-zois) | Άρτος Ζωής — Δελτίο Βιβλικών Μελετών | `cc-by-nc-nd-4.0` / `CC BY-NC-ND 4.0` | 6.24 MB | 3 εκ. | αυξάνεται περιοδικά | 2026-07-21 |
| [HCAVS](https://huggingface.co/datasets/glossAPI/HCAVS) | Περιοδικό HCAVS (κτηνιατρική) | `other` / `all-rights-reserved` ⚠️ | 5.7 MB | 2,3 εκ. | αυξάνεται περιοδικά | 2026-09-17 |
| [DYAS](https://huggingface.co/datasets/glossAPI/DYAS) | ΔΥΑΣ — βιβλιοθήκη ψηφιακών ανθρωπιστικών επιστημών | `cc-by-nc-sa-4.0` / `CC` ⚠️ | 1.4 MB | 760 χιλ. | αυξάνεται περιοδικά | 2026-09-08 |

## Εκπαίδευση

5 datasets · 827 εκ. tokens

| Dataset | Περιεχόμενο | Άδεια (HF / site) | Μέγεθος | Tokens | Τύπος πηγής | Τελ. αλλαγή |
|---|---|---|---|---|---|---|
| [libiep](https://huggingface.co/datasets/glossAPI/libiep) | Ιστορικά σχολικά εγχειρίδια (ΙΕΠ) | `cc-by-nc-sa-4.0` / `CC BY-NC-SA 4.0` | 1.46 GB | 510 εκ. | στατικό | 2026-07-21 |
| [Apothetirio_Kallipos](https://huggingface.co/datasets/glossAPI/Apothetirio_Kallipos) | Κάλλιπος — ακαδημαϊκά συγγράμματα | `cc-by-nc-sa-4.0` / `CC` ⚠️ | 572 MB | 196 εκ. | αυξάνεται περιοδικά | 2026-07-21 |
| [School_books](https://huggingface.co/datasets/glossAPI/School_books) | Σχολικά βιβλία Πρωτοβάθμιας και Δευτεροβάθμιας | _καμία_ / `CC BY-NC-ND 4.0` ⚠️ | 295.5 MB | 103 εκ. | στατικό | 2026-08-20 |
| [repository_edulll](https://huggingface.co/datasets/glossAPI/repository_edulll) | eDulll — ψηφιακή βιβλιοθήκη | `other` / `all-rights-reserved` ⚠️ | 34.4 MB | 17 εκ. | αυξάνεται περιοδικά | 2026-09-17 |
| [e-nautilia](https://huggingface.co/datasets/glossAPI/e-nautilia) | Εγχειρίδια Ακαδημιών Εμπορικού Ναυτικού | `cc-by-nc-nd-4.0` / `CC` ⚠️ | 1.46 MB | 1 εκ. | στατικό | 2026-07-21 |

## Λογοτεχνία, κλασικά και θρησκευτικά κείμενα

8 datasets · 147,7 εκ. tokens

| Dataset | Περιεχόμενο | Άδεια (HF / site) | Μέγεθος | Tokens | Τύπος πηγής | Τελ. αλλαγή |
|---|---|---|---|---|---|---|
| [Wikisource_Greek_texts](https://huggingface.co/datasets/glossAPI/Wikisource_Greek_texts) | Ελληνική Βικιθήκη | `cc-by-sa-3.0` / `CC` ⚠️ | 116.3 MB | 38 εκ. | αυξάνεται περιοδικά | 2026-07-21 |
| [1000_prwta_xronia_ellhnikhs](https://huggingface.co/datasets/glossAPI/1000_prwta_xronia_ellhnikhs) | Τα 1000 πρώτα χρόνια της ελληνικής | `cc-by-sa-4.0` / `cc-by-sa-4.0` | 104 MB | 33 εκ. | στατικό | 2026-07-21 |
| [openbook.gr](https://huggingface.co/datasets/glossAPI/openbook.gr) | openbook.gr | `cc-by-nc-sa-4.0` / `other` ⚠️ | 416 MB | 25,2 εκ. | αυξάνεται περιοδικά | 2026-09-17 |
| [klasikh_arx_ell_grammateia](https://huggingface.co/datasets/glossAPI/klasikh_arx_ell_grammateia) | Κλασική αρχαία ελληνική γραμματεία | `cc-by-sa-4.0` / `CC BY-NC-ND 4.0` ⚠️ | 63.8 MB | 20,4 εκ. | στατικό | 2026-07-21 |
| [Ellinika_Keimena_Project_Gutenberg](https://huggingface.co/datasets/glossAPI/Ellinika_Keimena_Project_Gutenberg) | Ελληνικά κείμενα του Project Gutenberg | `cc-by-4.0` / `CC` ⚠️ | 38.9 MB | 12,3 εκ. | στατικό | 2026-07-21 |
| [freebooks](https://huggingface.co/datasets/glossAPI/freebooks) | freebooks.gr | `other` / `other` | — | 12,2 εκ. | αυξάνεται περιοδικά | 2026-09-28 |
| [Ekklisiastika_Keimena](https://huggingface.co/datasets/glossAPI/Ekklisiastika_Keimena) | Λειτουργικά κείμενα της Ορθόδοξης Εκκλησίας | `cc-by-4.0` / `CC` ⚠️ | 16.7 MB | 6,5 εκ. | στατικό | 2026-07-21 |
| [dimodis_logotexnia](https://huggingface.co/datasets/glossAPI/dimodis_logotexnia) | Δημώδης λογοτεχνία | `other` / `CC` ⚠️ | 384 KB | 96 χιλ. | στατικό | 2026-07-21 |

## Τύπος και ΜΜΕ

3 datasets · 179 εκ. tokens

| Dataset | Περιεχόμενο | Άδεια (HF / site) | Μέγεθος | Tokens | Τύπος πηγής | Τελ. αλλαγή |
|---|---|---|---|---|---|---|
| [amna-press](https://huggingface.co/datasets/glossAPI/amna-press) | Ειδήσεις ΑΠΕ-ΜΠΕ | `other` / `other` | 1.48 GB | 158,2 εκ. | ενεργή πηγή | 2026-09-17 |
| [greek-national-theatre-corpus](https://huggingface.co/datasets/glossAPI/greek-national-theatre-corpus) | Τύπος για το Εθνικό Θέατρο | `cc-by-nc-nd-4.0` / `CC BY-NC-ND 4.0` | 42.58 MB | 11 εκ. | στατικό | 2026-07-21 |
| [ert-press](https://huggingface.co/datasets/glossAPI/ert-press) | Δελτία Τύπου ΕΡΤ | `other` / `all-rights-reserved` ⚠️ | 36.4 MB | 9,8 εκ. | ενεργή πηγή | 2026-09-17 |

## Οργανισμοί και κοινωνία των πολιτών

7 datasets · 778,8 εκ. tokens

| Dataset | Περιεχόμενο | Άδεια (HF / site) | Μέγεθος | Tokens | Τύπος πηγής | Τελ. αλλαγή |
|---|---|---|---|---|---|---|
| [ellakv2](https://huggingface.co/datasets/glossAPI/ellakv2) | Άρθρα ΕΕΛΛΑΚ και άλλων ιστοτόπων (v2) | `cc-by-nc-nd-4.0` / `CC` ⚠️ | 820 MB | 358 εκ. | ενεργή πηγή | 2026-07-21 |
| [istorima](https://huggingface.co/datasets/glossAPI/istorima) | Ιστορήμα — προφορική ιστορία | `cc-by-nc-nd-4.0` / `all-rights-reserved` ⚠️ | 416.02 MB | 138,9 εκ. | αυξάνεται περιοδικά | 2026-07-21 |
| [ecclesia](https://huggingface.co/datasets/glossAPI/ecclesia) | Εκκλησία της Ελλάδος (ιστότοπος) | `other` / `CC` ⚠️ | 294 MB | 136,4 εκ. | ενεργή πηγή | 2026-09-17 |
| [elivip](https://huggingface.co/datasets/glossAPI/elivip) | ΕΛΙΒΙΠ — Ελληνικό Ίδρυμα Βιβλίου και Πολιτισμού | `other` / `all-rights-reserved` ⚠️ | 277 MB | 114 εκ. | αυξάνεται περιοδικά | 2026-07-23 |
| [diaNEOsis](https://huggingface.co/datasets/glossAPI/diaNEOsis) | διαΝΕΟσις | `other` / `all-rights-reserved` ⚠️ | 60.3 MB | 23 εκ. | αυξάνεται περιοδικά | 2026-08-14 |
| [eellak-articles](https://huggingface.co/datasets/glossAPI/eellak-articles) | Άρθρα του δικτύου ιστοτόπων ΕΕΛΛΑΚ | `cc-by-sa-4.0` / `cc-by-sa-4.0` | 25.10 MB | 8,5 εκ. | ενεργή πηγή | 2026-07-21 |
| [heinrich_boell_stiftung](https://huggingface.co/datasets/glossAPI/heinrich_boell_stiftung) | Ίδρυμα Heinrich Böll (Ελλάδα) | `cc-by-nc-nd-4.0` / `CC BY-NC-ND 4.0` | 120 KB | 46 χιλ. | αυξάνεται περιοδικά | 2026-07-21 |

## Λεξικά και γλωσσικοί πόροι

2 datasets · 7,8 εκ. tokens

| Dataset | Περιεχόμενο | Άδεια (HF / site) | Μέγεθος | Tokens | Τύπος πηγής | Τελ. αλλαγή |
|---|---|---|---|---|---|---|
| [modern-greek-dictionary](https://huggingface.co/datasets/glossAPI/modern-greek-dictionary) | Λεξικό της Κοινής Νεοελληνικής (Τριανταφυλλίδη) | `cc-by-nc-nd-4.0` / `CC` ⚠️ | 33 MB | 4,9 εκ. | στατικό | 2026-07-21 |
| [95k_deigma_ellinikis](https://huggingface.co/datasets/glossAPI/95k_deigma_ellinikis) | Δείγμα 95 χιλ. προτάσεων σε 3 ποικιλίες | _καμία_ / `CC` ⚠️ | 28.3 MB | 2,9 εκ. | στατικό | 2026-07-21 |

## Training data μοντέλων

3 datasets

| Dataset | Περιεχόμενο | Άδεια (HF / site) | Μέγεθος | Tokens | Τύπος πηγής | Τελ. αλλαγή |
|---|---|---|---|---|---|---|
| [apertus-8b-greek-cpt-modern-greek-train](https://huggingface.co/datasets/glossAPI/apertus-8b-greek-cpt-modern-greek-train) | Greek Apertus 8B — continued pretraining data | _καμία_ / — | — | — | παράγωγο | 2026-10-30 |
| [greek-apertus-sft-data](https://huggingface.co/datasets/glossAPI/greek-apertus-sft-data) | Greek Apertus 8B — SFT data (στάδιο 1) | `other` / — | — | — | παράγωγο | 2026-10-02 |
| [greek-apertus-post-training-data](https://huggingface.co/datasets/glossAPI/greek-apertus-post-training-data) | Greek Apertus 8B — post-training data (στάδια 2–3) | `other` / — | — | — | παράγωγο | 2026-10-07 |

## Σημειώσεις

- **95k_deigma_ellinikis**: Συνδέεται με το μοντέλο Kategoriopoiitis_Ellinikon_Poikilion. Κώδικας: [eellak/glossAPI/tree/master/Greek_variety_classification](https://github.com/eellak/glossAPI/tree/master/Greek_variety_classification)
- **eurlex-greek-legislation**: Η dataset card δηλώνει συλλογή έως 20/6/2025.
- **openarchives.gr**: Επεξεργάστηκε με το pipeline του glossAPI σε GPU στο AWS (βλ. archive/docs/aws_job_distribution.md στο repo του κώδικα· τα scripts εκείνης της διαδικασίας δεν είναι στο repo).
- **openbook.gr**: Η έκδοση V1.0 φιλοξενείται πλέον στο Mozilla Data Collective (βλ. dataset card στο HF).
- **eellak-articles**: Βλ. και το ellakv2 (ευρύτερη, νεότερη συλλογή).
- **artos-zois**: Στο site εμφανίζεται ως «artoszois (version 2)».
- **e-nautilia**: Στο site εμφανίζεται ως «version 2».
- **archetai**: Νέα και αρχαία ελληνικά.
- **libiep**: Εκτεταμένη κάλυψη ιστορικών ποικιλιών της γραπτής ελληνικής.
- **diavgeia**: Το μεγαλύτερο dataset (~65% των tokens). Η dataset card το χαρακτηρίζει «ongoing» και όχι ακόμη πλήρες ιστορικό αρχείο· λείπουν ολόκληρα έτη. Σαρωμένα PDF χωρίς κείμενο εξαιρέθηκαν και καταγράφηκαν ως «χρειάζονται OCR».
- **hellenic-parliament-legislative-work**: Στο glossapi.gr, το μέγεθος (39.4 MB) και τα tokens (70M) δεν συμφωνούν μεταξύ τους.
- **Bank_of_Greece**: Η dataset card παραπέμπει στους όρους χρήσης της ΤτΕ, που πρέπει να ελέγχονται πριν από αναδιανομή ή εμπορική χρήση.
- **apertus-8b-greek-cpt-modern-greek-train**: Δεδομένα του continued pretraining του Greek Apertus 8B (49,6 εκατ. γραμμές στο HF). Το repo του κώδικα περιέχει scripts καθαρισμού του HPLT στον φάκελο cleaning_scripts/.
