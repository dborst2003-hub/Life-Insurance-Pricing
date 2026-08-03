import pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
female_table = pd.read_csv(ROOT / "data" / "raw" / "fltper_1x1.txt", sep = r"\s+", skiprows = 2)
male_table = pd.read_csv(ROOT / "data" / "raw" / "mltper_1x1.txt", sep = r"\s+", skiprows = 2)
female_table["Sex"] = "Female"
male_table["Sex"] = "Male"
life_table = pd.concat([female_table, male_table], ignore_index = True)
life_table = life_table[life_table["Year"] == 2024]
print(life_table["Age"].dtype)
life_table["Age"] = life_table["Age"].replace("110+", "110")
keep = [
    "Age", 
    "qx", 
    "lx",
    "ex",
    "Sex"
]
life_table = life_table[keep]
life_table.to_csv(ROOT / "data" / "processed" / "life_table.csv", index = False)