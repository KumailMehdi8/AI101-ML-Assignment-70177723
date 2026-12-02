# Data: Flickr8k (Kaggle `adityajn105/flickr8k`)

Not committed to Git (about 1 GB). Source: https://www.kaggle.com/datasets/adityajn105/flickr8k
(8,091 images, 5 captions each = 40,455 captions; original dataset: Hodosh, Young and Hockenmaier, JAIR 2013).

Layout the notebook expects:

```
Images/            8,091 JPEG files
captions.txt       header "image,caption", one caption per line
```

## Kaggle (recommended, free T4 GPU)
1. Open the notebook on Kaggle (*Create > Import Notebook*, upload `C3_notebook.ipynb`).
2. *Add Input* -> search `adityajn105/flickr8k` -> add. It is mounted read-only under `/kaggle/input/` (the notebook
   searches for `captions.txt` there, so the exact sub-folder name does not matter).
3. *Settings*: Accelerator = GPU T4, Internet = On (ResNet-50 ImageNet weights from download.pytorch.org;
   optional zero-shot BLIP from Hugging Face).
4. *Run all*. Then download `C3_outputs.zip` from the Output tab and the executed notebook (*File > Download notebook*).

## Local / Colab
Download with the Kaggle API (needs your own Kaggle token):

```bash
kaggle datasets download -d adityajn105/flickr8k -p data/flickr8k --unzip
```

so that `data/flickr8k/captions.txt` and `data/flickr8k/Images/` exist.

Generated files (cached ResNet-50 features, about 1.6 GB, and model checkpoints) go to `checkpoints/` and are git-ignored.
