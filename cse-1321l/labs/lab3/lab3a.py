# Class: CSE 1321L
# Lab: 3A
# Rewritten: December 2026
#
# For this lab I had to prompt the user for their current balance on their credit card and their annual percentage rate. Then calculate monthly percentage rate and minimum payment.

# Ask user for their amount owed and APR
owed = float(input('Amount owed: $'))
apr = float(input('APR: '))

# Calculate the Monthly Percentage Rate (MPR)
mpr = apr / 12

# Calculate the Minimum Payment
min_payment = owed * (mpr / 100)

# print the MPR and minimum payment
print(f'Monthly percentage rate: {round(mpr, 3)}')
print(f'Minimum payment: ${round(min_payment, 2)}')