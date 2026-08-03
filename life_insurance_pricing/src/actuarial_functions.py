#fix this iloc statements so if the data is sorted it still produces correct input:
# search for the correct age with loc
#maybe also automize max_Age

MAX_AGE = 110

def discount_factor(i) :
    return 1 / (1 + i)

def present_value(payment_amount, years, i) :
    return payment_amount * discount_factor(i) ** years

def survival_probability(age, years_to_survive, table) :
    return table.loc[table["Age"] == age + years_to_survive, "lx"].iloc[0] / table.loc[table["Age"] == age, "lx"].iloc[0]

# probability of survivng from age to attained_age but then dying on year attained_age
def death_probability(age, attained_age, table) :
    return survival_probability(age, attained_age - age, table) * table.loc[table["Age"] == attained_age, "qx"].iloc[0]