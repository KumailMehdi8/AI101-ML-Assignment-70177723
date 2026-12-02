# Data: Concrete Compressive Strength (UCI id 165)

Not committed to Git. The notebook downloads it automatically:

```python
!pip install ucimlrepo
from ucimlrepo import fetch_ucirepo
concrete = fetch_ucirepo(id=165)
```

Manual download: https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength (put `Concrete_Data.xls` in this folder).

1,030 samples, 8 numeric inputs (cement, blast-furnace slag, fly ash, water, superplasticizer, coarse and fine aggregate in kg/m^3; age in days), target: compressive strength in MPa. Licence: CC BY 4.0.

Citation: I.-C. Yeh, "Modeling of strength of high-performance concrete using artificial neural networks", Cement and Concrete Research, 28(12), 1797-1808, 1998.
