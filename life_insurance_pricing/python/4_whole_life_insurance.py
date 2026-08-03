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

def whole_life_apv (age, sex, face_amount, i) :
    apv = 0
    for t in range(MAX_AGE + 1 - age) :
        apv += present_value(face_amount, t + 1, i) * death_probability(age, age + t, get_table(sex))
    return apv

def whole_life_net_premium (age, sex, face_amount, i) :
    annuity_value = 0
    for t in range(MAX_AGE + 1 - age) :
        annuity_value += present_value(1, t, i) * survival_probability(age, t, get_table(sex))
    return whole_life_apv(age, sex, face_amount, i) / annuity_value

life_table["Whole_Life_Insurance"] = life_table.apply(
    lambda  row : whole_life_apv(row["Age"], row["Sex"], 1, 0.05), axis = 1
)
life_table["Whole_Life_Net_Premium"] = life_table.apply(
    lambda  row : whole_life_net_premium(row["Age"], row["Sex"], 1, 0.05), axis = 1
)
life_table["Whole_Life_Higher_i"] = life_table.apply(
    lambda  row : whole_life_apv(row["Age"], row["Sex"], 1, 0.06), axis = 1
)
life_table["Whole_Life_Lower_i"] = life_table.apply(
    lambda  row : whole_life_apv(row["Age"], row["Sex"], 1, 0.04), axis = 1
)
male = life_table[life_table["Sex"] == "Male"].copy()
female = life_table[life_table["Sex"] == "Female"].copy()

plt.plot(male["Age"], male["Whole_Life_Insurance"], label = "Male")
plt.plot(female["Age"], female["Whole_Life_Insurance"], label = "Female")
plt.xlabel("Age")
plt.ylabel("Whole Life Insurance Actuarial Present Value")
plt.title("Whole Life Insurance APV by Age")
plt.legend()
plt.savefig(ROOT / "outputs" / "figures" / "whole_life_insurance_apv.png", dpi = 300, bbox_inches = "tight")
plt.close()

plt.plot(male["Age"], male["Whole_Life_Insurance"], label = "i = 0.05")
plt.plot(male["Age"], male["Whole_Life_Higher_i"], label = "i = 0.06")
plt.plot(male["Age"], male["Whole_Life_Lower_i"], label = "i = 0.04")
plt.xlabel("Age")
plt.ylabel("Whole Life Insurance Actuarial Present Value")
plt.title("Whole Life Insurance APV by Age, different interest rates")
plt.legend()
plt.savefig(ROOT / "outputs" / "figures" / "whole_life_insurance_apv_interest_rate_comp", dpi = 300, bbox_inches = "tight")
plt.close()

#should i do log graphs for the net premiums?
plt.plot(male["Age"], male["Whole_Life_Net_Premium"], label = "Male")
plt.plot(female["Age"], female["Whole_Life_Net_Premium"], label = "Female")
plt.xlabel("Age")
plt.ylabel("Whole Life Insurance Annual Net Premium")
plt.title("Whole Life Insurance Annual Net Premium by Age")
plt.legend()
plt.savefig(ROOT / "outputs" / "figures" / "whole_life_net_premium.png", dpi = 300, bbox_inches = "tight")
plt.close()

life_table = life_table.drop(["Whole_Life_Net_Premium", "Whole_Life_Higher_i", "Whole_Life_Lower_i"], axis = 1)
life_table.to_csv(ROOT / "data" / "processed" / "master_life_table.csv", index = False)