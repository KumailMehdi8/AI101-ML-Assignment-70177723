# AI-101 ML Assignment: Three Data Modalities

| | |
|---|---|
| Name | Kumail Mehdi |
| Roll no. | 70177723 |
| Section | B |

## Graded tasks (one per pool)

| Pool | Task | Notebook | Report |
|---|---|---|---|
| A (numerical) | A3 Dry Bean Varieties | [A3_notebook.ipynb](A3_Dry_Bean/A3_notebook.ipynb) | [report](A3_Dry_Bean/report/) |
| B (numerical + text) | B1 Fake Job Postings | [B1_notebook.ipynb](B1_Fake_Job_Postings/B1_notebook.ipynb) | [report](B1_Fake_Job_Postings/report/) |
| C (seq2seq) | C2 News Summarisation (XSum) | [C2_notebook.ipynb](C2_News_Summarisation/C2_notebook.ipynb) | [report](C2_News_Summarisation/report/) |

Bonus tasks (attempting all nine):

| Pool | Task | Notebook | Report |
|---|---|---|---|
| A | A1 Breast Cancer Diagnosis | [A1_notebook.ipynb](A1_Breast_Cancer/A1_notebook.ipynb) | [report](A1_Breast_Cancer/report/) |
| A | A2 Concrete Strength | [A2_notebook.ipynb](A2_Concrete_Strength/A2_notebook.ipynb) | [report](A2_Concrete_Strength/report/) |
| B | B2 Wine Review Scores | [B2_notebook.ipynb](B2_Wine_Reviews/B2_notebook.ipynb) | [report](B2_Wine_Reviews/report/) |
| B | B3 Clothing Review Ratings | [B3_notebook.ipynb](B3_Clothing_Reviews/B3_notebook.ipynb) | [report](B3_Clothing_Reviews/report/) |
| C | C1 English to Urdu Translation | [C1_notebook.ipynb](C1_English_Urdu_Translation/C1_notebook.ipynb) | [report](C1_English_Urdu_Translation/report/) |
| C | C3 Image Captioning | [C3_notebook.ipynb](C3_Image_Captioning/C3_notebook.ipynb) | [report](C3_Image_Captioning/report/) |

## How to run

1. `pip install -r requirements.txt` (Python 3.11). C1, C2 and C3 need a GPU: use Google Colab (T4) or a Kaggle notebook.
2. Download each dataset as described in `<task>/data/README.md`.
3. Open a notebook, *Restart & Run All*. Seed = 42. Figures go to `figures/`, LaTeX tables and key numbers to `tables/`.
4. Reports: compile `<task>/report/source/<ID>_report.tex` (Overleaf or `pdflatex`). They read `figures/` and `tables/` automatically.

AI use: see [AI_DISCLOSURE.md](AI_DISCLOSURE.md).
