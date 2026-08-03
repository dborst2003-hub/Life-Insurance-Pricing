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

def get_table(sex) :
    if sex == "Male" :
        return male
    elif sex == "Female" :
        return female
    else :
         raise ValueError("Sex must be 'Male' or 'Female'.")

# annuity due
def temp_annuity_apv (age, sex, annual_payment, term_length, i) :
    max_term = min(term_length, MAX_AGE + 1 - age)
    annuity_apv = 0
    for t in range(max_term) :
        annuity_apv += present_value(annual_payment, t, i) * survival_probability(age, t, get_table(sex))
    return annuity_apv
# Assuming the premium is a single net premium paid at time 0, premium = apv of annuity

def whole_life_annuity_apv (age, sex, annual_payment, i) :
    annuity_apv = 0
    for t in range(MAX_AGE + 1 - age) : 
        annuity_apv += present_value(annual_payment, t, i) * survival_probability(age, t, get_table(sex))
    return annuity_apv

life_table["5_Year_Temporary_Life_Annuity_Due"] = life_table.apply(
    lambda row : temp_annuity_apv(row["Age"], row["Sex"], 1, 5, 0.05), axis = 1
)

life_table["10_Year_Temporary_Life_Annuity_Due"] = life_table.apply(
    lambda row : temp_annuity_apv(row["Age"], row["Sex"], 1, 10, 0.05), axis = 1
)

life_table["20_Year_Temporary_Life_Annuity_Due"] = life_table.apply(
    lambda row : temp_annuity_apv(row["Age"], row["Sex"], 1, 20, 0.05), axis = 1
)

life_table["Whole_Life_Annuity_Due"] = life_table.apply(
    lambda row : whole_life_annuity_apv(row["Age"], row["Sex"], 1, 0.05), axis = 1
)
life_table["Whole_Life_Annuity_Due_Higher_i"] = life_table.apply(
    lambda row : whole_life_annuity_apv(row["Age"], row["Sex"], 1, 0.06), axis = 1
)
life_table["Whole_Life_Annuity_Due_Lower_i"] = life_table.apply(
    lambda row : whole_life_annuity_apv(row["Age"], row["Sex"], 1, 0.04), axis = 1
)
male = life_table[life_table["Sex"] == "Male"].copy()
female = life_table[life_table["Sex"] == "Female"].copy()

plt.plot(male["Age"], male["5_Year_Temporary_Life_Annuity_Due"], label = "5-Year")
plt.plot(male["Age"], male["10_Year_Temporary_Life_Annuity_Due"], label = "10-Year")
plt.plot(male["Age"], male["20_Year_Temporary_Life_Annuity_Due"], label = "20-Year")
plt.plot(male["Age"], male["Whole_Life_Annuity_Due"], label = "Whole-Life")
plt.xlabel("Age")
plt.ylabel("Life-Contingent Annuity Actuarial Present Value")
plt.title("Male Life Annuitiy APV by Age")
plt.legend()
plt.savefig(ROOT / "outputs" / "figures" / "life_annuitiy_apv.png", dpi = 300, bbox_inches = "tight")
plt.close()

plt.plot(male["Age"], male["Whole_Life_Annuity_Due"], label = "Male")
plt.plot(female["Age"], female["Whole_Life_Annuity_Due"], label = "Female")
plt.xlabel("Age")
plt.ylabel("Whole Life Annuity Actuarial Present Value")
plt.title("Whole Life Annuitiy APV by Age")
plt.legend()
plt.savefig(ROOT / "outputs" / "figures" / "whole_life_annuity.png", dpi = 300, bbox_inches = "tight")
plt.close()

plt.plot(male["Age"], male["Whole_Life_Annuity_Due"], label = "i = 0.05")
plt.plot(male["Age"], male["Whole_Life_Annuity_Due_Higher_i"], label = "i = 0.06")
plt.plot(male["Age"], male["Whole_Life_Annuity_Due_Lower_i"], label = "i = 0.04")
plt.xlabel("Age")
plt.ylabel("Whole Life Annuity APV")
plt.title("Male Whole Life Annuitiy APV by Age, different interest rates")
plt.legend()
plt.savefig(ROOT / "outputs" / "figures" / "whole_life_annuity_interest_rate_comp.png", dpi = 300, bbox_inches = "tight")
plt.close()

life_table.drop(["Whole_Life_Annuity_Due_Higher_i", "Whole_Life_Annuity_Due_Lower_i"], axis = 1)
life_table.to_csv(ROOT / "data" / "processed" / "master_life_table.csv", index = False)