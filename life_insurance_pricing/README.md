# Life Insurance Product Pricing with Human Mortality Data

## Overview
This project develops a life insurance and annuity pricing framework in Python using mortality data from the Human Mortality Database (HMD). Starting from raw life tables, the project cleans and analyzes mortality data before implementing actuarial pricing models for several life-contingent products.

## Objective
The objectives of this project are to build reusable actuarial functions for different life insurance and annuity products, compare prices across age, sex, interest rate, and term lengths, and to produce a comprehensive actuarial life table containing mortality data and prices of different insurance products.

## Dataset
Source: [Human Mortality Database (HMD)] (https://www.mortality.org/Country/Country?cntr=USA)
This project utilized both female and male 1x1 life tables which included information on mortality rate, age, number of survivors, and life expectancy.

## Data Preparation
The raw data files were combined and the important variables were kept such as age, sex, and qx (mortality rate).

## Data Analysis
An introductory analysis of the data was conducted, producing visualizations for relationships such as mortality vs age and survivorship by age. Mortality seemed to have an exponential relationship compared to age, and life expectancy had a mostly linear relationship against age. Males had a slightly higher mortality rate and lower life expectancy across most ages compared to females.

## Actuarial Functions
Important actuarial functions were created so that they could be called by other files at ease.

## Products Modeled

### Term Life Insurance
Created functions for the actuarial present value (APV) and annual net premiums of term life insurance products. Compared and created a visualization for APVs of term insurances for males against age for 5-year, 10-year, and 20-year terms, and did the same for net premiums. Then compared APV against age for different interest rates.

### Whole Life insurance
Created functions for the APV and annual net premiums of whole life insurance products. Compared male vs female APVs against age and then annual net premiums against age, and compared APV of whole life insurance for males against age for different interest rates.

### Life Contingent Annuity Dues
Created functions for the APV of temporary life and whole life annuities. Compared APVs for different term lengths against whole life annuities for males against age, and then compared male vs female APVs of whole life annuities against age. Finally, analyzed how APV changed for male whole life insurance against age for different interest rates.

### Pure Endowments
Created function for the APV of pure endowments. Compared APVs for male 5-year, 10-year, and 20-year pure endowments against age, and compared 5-year pure endowments against age with different interest rates.

### Visualizations
The project includes visualizations of both mortality experience and product pricing. The comparisons discussed above are located in the outputs folder of this project.

## Master Life Table
The master life table located in the processed folder under data contains complete information of mortality rates and pricing of different insurance products for each age. This table calculates these products with the assumption of an interest rate of 0.05, and a face_value of 1 for all life insurance products, and an annual annuity payment of 1 for annuity products. The included insurance products are as follows: 5-Year term insurance, 10- year term insurance, 20-year term insurance, whole life insurance, 5-year life annuity, 10-year life annuity, 20-year life annuity, whole life annuity, 5-year pure endowment, 10-year pure endowment, and a 20-year pure endowment.

## Key Findings
Analysis of the Human Mortality Database demonstrated clear relationships between age, mortality, and the pricing of life-contingent products. Mortality rates tended to increase steadily with age, leading to higher APVs for life insurance products as the likelihood of death during the coverage period increased. Consistent with the underlying mortality experience, female policyholders generally exhibited lower insurance costs and higher annuity values than males due to their longer life expectancy. Product duration also had a significant impact on pricing, with longer-term insurance contracts producing higher expected present values than shorter-term policies. Additionally, increasing the assumed interest rate reduced the present value of future benefits.

## Conclusion
This project demonstrates the complete development of an actuarial pricing framework using real-world mortality data and Python. Beginning with raw life tables from the Human Mortality Database, the project progressed through data cleaning, exploratory mortality analysis, and pricing of multiple life-contingent products, creating a table that can be used to easily look up values of each product for any age. The resulting master life table and pricing models provide a flexible foundation for future enhancements such as reserve calculations, gross premium modeling, and more advanced mortality assumptions.