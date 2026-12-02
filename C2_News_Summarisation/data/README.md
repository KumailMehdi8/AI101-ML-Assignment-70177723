# Data: XSum (EdinburghNLP/xsum)

Not committed to Git. The notebook downloads it from Hugging Face:

```python
from datasets import load_dataset
raw = load_dataset('EdinburghNLP/xsum')
```

Source: https://huggingface.co/datasets/EdinburghNLP/xsum

Generated files (tokeniser corpus, checkpoints) go to `data/` and `checkpoints/` and are git-ignored.
