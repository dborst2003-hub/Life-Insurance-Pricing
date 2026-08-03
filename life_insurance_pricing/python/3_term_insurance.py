import pandas as pd
import sys
from pathlib import Path
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))
from actuarial_functions import (MAX_AGE, discount_factor, present_value, survival_probability, death_probability)
life_table = pd.read_csv(ROOT / "data" / "processed" / "life_table.csv")
male = life_table[life_table["Sex"] == "Male"].copy()
female = life_table[life_table["Sex"] == "Female"].copy()

def get_table (sex) :
    if sex == "Male" :
        return male
    elif sex == "Female" :
        return female
    else :
         raise ValueError("Sex must be 'Male' or 'Female'.")

def term_insurance_apv (age, sex, face_amount, term_length, i) :
    max_term = min(term_length, MAX_AGE + 1 - age)
    apv = 0
    for t in range(max_term) :
        apv += present_value(face_amount, t + 1, i) * death_probability(age, age + t, get_table(sex))
    return apv

# Calculating the net premium assuming premium is paid as a non-deferred annual life contingent annuity due for term_length years
def term_insurance_net_annual_premium (age, sex, face_amount, term_length, i) :    
    max_term = min(term_length, MAX_AGE + 1 - age)
    annuity_value = 0
    for t in range(max_term) : 
        annuity_value += present_value(1, t, i) * survival_probability(age, t, get_table(sex))
    return term_insurance_apv(age, sex, face_amount, term_length, i) / annuity_value

# Now, adding 10 year and 20 year term insurances to our life table for each age, assuming i = 0.05 & face_amount = 1
# define two functions here maybe one
life_table["5_Year_Term_Insurance"] = life_table.apply(
    lambda row : term_insurance_apv(row["Age"], row["Sex"], 1, 5, 0.05), axis = 1
)
life_table["10_Year_Term_Insurance"] = life_table.apply(
    lambda row : term_insurance_apv(row["Age"], row["Sex"], 1, 10, 0.05), axis = 1
)
life_table["20_Year_Term_Insurance"] = life_table.apply(
    lambda row : term_insurance_apv(row["Age"], row["Sex"], 1, 20, 0.05), axis = 1
)
life_table["5_Year_Net_Premium"] = life_table.apply(
    lambda row : term_insurance_net_annual_premium(row["Age"], row["Sex"], 1, 5, 0.05), axis = 1
)
life_table["10_Year_Net_Premium"] = life_table.apply(
    lambda row : term_insurance_net_annual_premium(row["Age"], row["Sex"], 1, 10, 0.05), axis = 1
)
life_table["20_Year_Net_Premium"] = life_table.apply(
    lambda row : term_insurance_net_annual_premium(row["Age"], row["Sex"], 1, 20, 0.05), axis = 1
)
life_table["5_Year_Term_Higher_i"] = life_table.apply(
    lambda row : term_insurance_apv(row["Age"], row["Sex"], 1, 5, 0.06), axis = 1
)
life_table["5_Year_Term_Lower_i"] = life_table.apply(
    lambda row : term_insurance_apv(row["Age"], row["Sex"], 1, 5, 0.04), axis = 1
)
male = life_table[life_table["Sex"] == "Male"].copy()
female = life_table[life_table["Sex"] == "Female"].copy()
#i want to graph males 5 year term insurance apv vs 10 yr vs 20 yr
plt.plot(male["Age"], male["5_Year_Term_Insurance"], label = "5-Year")
plt.plot(male["Age"], male["10_Year_Term_Insurance"], label = "10-Year")
plt.plot(male["Age"], male["20_Year_Term_Insurance"], label = "20-Year")
plt.xlabel("Age")
plt.ylabel("Term Insurance Actuarial Present Value")
plt.title("Male Term Insurance APV by Age")
plt.legend()
plt.savefig(ROOT / "outputs" / "figures" / "term_insurance_apv.png", dpi = 300, bbox_inches = "tight")
plt.close()

plt.plot(male["Age"], male["5_Year_Term_Insurance"], label = "i = 0.05")
plt.plot(male["Age"], male["5_Year_Term_Higher_i"], label = "i = 0.06")
plt.plot(male["Age"], male["5_Year_Term_Lower_i"], label = "i = 0.04")
plt.xlabel("Age")
plt.ylabel("5-Year Insurance Actuarial Present Value")
plt.title("Male 5-Year Term Insurance APV by Age, different interest rates")
plt.legend()
plt.savefig(ROOT / "outputs" / "figures" / "term_insurance_apv_interest_rate_comp.png", dpi = 300, bbox_inches = "tight")
plt.close()

# then do males 5 year term insurance annual net premium vs 10 yr vs 20 yr
plt.plot(male["Age"], male["5_Year_Net_Premium"], label = "5-Year")
plt.plot(male["Age"], male["10_Year_Net_Premium"], label = "10-Year")
plt.plot(male["Age"], male["20_Year_Net_Premium"], label = "20-Year")
plt.xlabel("Age")
plt.ylabel("Term Insurance Annual Net Premium")
plt.title("Male Term Insurance Annual Net Premium by Age")
plt.legend()
plt.savefig(ROOT / "outputs" / "figures" / "term_insurance_net_premium.png", dpi = 300, bbox_inches = "tight")
plt.close()

life_table = life_table.drop(["5_Year_Net_Premium", "10_Year_Net_Premium", "20_Year_Net_Premium", "5_Year_Term_Higher_i", "5_Year_Term_Lower_i"], axis = 1)
life_table.to_csv(ROOT / "data" / "processed" / "master_life_table.csv", index = False)