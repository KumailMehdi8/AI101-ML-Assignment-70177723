# Data: Wine Reviews (WineEnthusiast)

Not committed to Git. Download `winemag-data-130k-v2.csv` into this folder:

```bash
pip install kaggle   # needs a Kaggle API token (kaggle.json)
kaggle datasets download -d zynicide/wine-reviews --unzip -p data/
```

Only `winemag-data-130k-v2.csv` is used (the zip also holds a 150k CSV and a JSON file; they can be deleted).
The notebook also reads the downloaded `wine-reviews.zip` directly if it is placed here unextracted.

Source: https://www.kaggle.com/datasets/zynicide/wine-reviews (scraped from WineEnthusiast, licence CC BY-NC-SA 4.0)

In a Kaggle notebook use *Add Input* instead; the notebook finds `/kaggle/input/.../winemag-data-130k-v2.csv` itself.
On Colab, upload the CSV (or the zip) to `/content` with the Files panel.
