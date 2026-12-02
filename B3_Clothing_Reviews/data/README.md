# Data: Women's E-Commerce Clothing Reviews

Not committed to Git. Download `Womens Clothing E-Commerce Reviews.csv` (23,486 reviews x 10 columns, ~8 MB) into this folder:

```bash
pip install kaggle   # needs a Kaggle API token (kaggle.json)
kaggle datasets download -d nicapotato/womens-ecommerce-clothing-reviews --unzip -p data/
```

Source: https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews (licence CC0: Public Domain)

Or download the zip by hand from the Kaggle page (Download button, needs a free Kaggle account) and unzip it here,
so that the file is `B3_Clothing_Reviews/data/Womens Clothing E-Commerce Reviews.csv`.

In a Kaggle notebook use *Add Input* instead; the notebook finds `/kaggle/input/...` itself.
On Colab, upload the CSV (or the zip) into `/content` with the Files panel.

Columns used: `Title`, `Review Text` (merged into one text field), `Age`, `Positive Feedback Count`,
`Division Name`, `Department Name`, `Class Name`; target `Rating` (1-5).
`Recommended IND` is **not** used as an input (leakage), and `Clothing ID` is not used (an item identifier, not a feature).
