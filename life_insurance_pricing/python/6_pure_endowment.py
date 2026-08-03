import pandas as pd
import sys
from pathlib import Path
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))
from actuarial_functions import (MAX_AGE, discount_factor, present_value, survival_probability, death_probability)
life_table = pd.read_csv(ROOT / "data" / "processed" / "master_life_table.csv")
male = life_table[life_table["Sex"] == "Male"].copy()
female = life_table[life_table["Sex"] == "Female"].copy()

def get_table (sex) :
    if sex == "Male" :
        return male
    elif sex == "Female" :
        return female
    else :
         raise ValueError("Sex must be 'Male' or 'Female'.")

def pure_endowment_apv (age, sex, face_amount, years_to_live, i) :
    if age + years_to_live > MAX_AGE :
        return 0
    else :
        return present_value(face_amount, years_to_live, i) * survival_probability(age, years_to_live, get_table(sex))

life_table["5_Year_Pure_Endowment"] = life_table.apply(
    lambda row : pure_endowment_apv(row["Age"], row["Sex"], 1, 5, 0.05), axis = 1
)
life_table["10_Year_Pure_Endowment"] = life_table.apply(
    lambda row : pure_endowment_apv(row["Age"], row["Sex"], 1, 10, 0.05), axis = 1
)
life_table["20_Year_Pure_Endowment"] = life_table.apply(
    lambda row : pure_endowment_apv(row["Age"], row["Sex"], 1, 20, 0.05), axis = 1
)
life_table["5_Year_Higher_i"] = life_table.apply(
    lambda row : pure_endowment_apv(row["Age"], row["Sex"], 1, 5, 0.06), axis = 1
)
life_table["5_Year_Lower_i"] = life_table.apply(
    lambda row : pure_endowment_apv(row["Age"], row["Sex"], 1, 5, 0.04), axis = 1
)

male = life_table[life_table["Sex"] == "Male"].copy()
female = life_table[life_table["Sex"] == "Female"].copy()

plt.plot(male["Age"], male["5_Year_Pure_Endowment"], label = "5-Year")
plt.plot(male["Age"], male["10_Year_Pure_Endowment"], label = "10-Year")
plt.plot(male["Age"], male["20_Year_Pure_Endowment"], label = "20-Year")
plt.xlabel("Age")
plt.ylabel("Pure Endowment Actuarial Present Value")
plt.title("Pure Endowment APV by Age")
plt.legend()
plt.savefig(ROOT / "outputs" / "figures" / "pure_endowment_apv.png", dpi = 300, bbox_inches = "tight")
plt.close()

plt.plot(male["Age"], male["5_Year_Pure_Endowment"], label = "i = 0.05")
plt.plot(male["Age"], male["5_Year_Higher_i"], label = "i = 0.06")
plt.plot(male["Age"], male["5_Year_Lower_i"], label = "i = 0.04")
plt.xlabel("Age")
plt.ylabel("5 Year Pure Endowment APV")
plt.title("5 Year Pure Endowment by Age, different interest rates")
plt.legend()
plt.savefig(ROOT / "outputs" / "figures" / "pure_endowment_interest_rate_comp.png", dpi = 300, bbox_inches = "tight")
plt.close()

life_table.drop(["5_Year_Higher_i", "5_Year_Lower_i"], axis = 1)
life_table.to_csv(ROOT / "data" / "processed" / "master_life_table.csv", index = False)