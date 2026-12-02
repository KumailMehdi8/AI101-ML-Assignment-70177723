# Data: OPUS-100 English-Urdu (Helsinki-NLP/opus-100, config en-ur)

Not committed to Git. The notebook downloads it from Hugging Face:

```python
from datasets import load_dataset
raw = load_dataset('Helsinki-NLP/opus-100', 'en-ur')   # train ~753k pairs, validation 2,000, test 2,000
```

Source: https://huggingface.co/datasets/Helsinki-NLP/opus-100
Pre-trained comparison model (also downloaded by the notebook): https://huggingface.co/Helsinki-NLP/opus-mt-en-ur

Cleaning (empty, duplicate, no Urdu script, > 30 tokens, length ratio > 3) is done in the notebook; the
counts per filter are saved to `tables/C1_cleaning.csv`. A random 80,000-pair subset (seed 42) of the
cleaned training data is used for training.

Generated files (SentencePiece corpora, tokeniser models, checkpoints) go to `data/` and `checkpoints/`
and are git-ignored.
