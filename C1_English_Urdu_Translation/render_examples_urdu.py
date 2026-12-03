"""Re-render the ten example translations (tables/C1_examples.csv, written by the notebook) with a font that
has Urdu glyphs. The Kaggle image has no Urdu font, so figures/C1_examples.png shows empty boxes.
Run locally (Windows fonts): python render_examples_urdu.py  -> figures/C1_examples_urdu.pdf/.png
Only the drawing changes; the text is exactly the notebook output."""
import textwrap
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import font_manager

FONT = 'C:/Windows/Fonts/arial.ttf'  # Arial covers Latin and Arabic/Urdu letters
font_manager.fontManager.addfont(FONT)
plt.rcParams['font.family'] = font_manager.FontProperties(fname=FONT).get_name()

def ur(s, width=34):
    lines = textwrap.wrap(str(s), width) or ['']
    return '\n'.join(lines)  # matplotlib >= 3.11 shapes right-to-left Urdu itself

def en(s, width=34):
    return '\n'.join(textwrap.wrap(str(s), width))

d = pd.read_csv('tables/C1_examples.csv')
cols = [('Source (English)', 'source', en), ('Reference (Urdu)', 'reference', ur),
        ('Model 1, beam 4', 'model1_beam', ur), ('Model 2 (pre-trained)', 'model2_pretrained', ur)]
cells = [[f(r[c]) for _, c, f in cols] for _, r in d.iterrows()]
fig, ax = plt.subplots(figsize=(10, 6.2))
ax.axis('off')
t = ax.table(cellText=cells, colLabels=[h for h, _, _ in cols], loc='center', cellLoc='left')
t.auto_set_font_size(False)
t.set_fontsize(7)
for (r, c), cell in t.get_celld().items():
    cell.set_height(0.088 if r else 0.04)
    cell.set_linewidth(0.3)
    if r == 0:
        cell.set_text_props(weight='bold')
    elif c > 0:
        cell.set_text_props(ha='right')
        cell._loc = 'right'
plt.tight_layout()
for ext in ('pdf', 'png'):
    fig.savefig(f'figures/C1_examples_urdu.{ext}', dpi=200, bbox_inches='tight')
print('saved figures/C1_examples_urdu.pdf/.png')
