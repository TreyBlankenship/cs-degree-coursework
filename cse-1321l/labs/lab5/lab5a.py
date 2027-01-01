# Class: CSE 1321L
# Lab: 5A
# Rewritten: January 2027
#
# For this lab I had to use a for loop to ask the user for 10 positive integers and display the largest one entered.

print('Please enter 10 numbers and this program will display the largest.')
largest = float('-inf')
for num in range(1, 11):
    current = int(input(f'Please enter number {num}: '))
    if current > largest:
        largest = current
print()
print(f'The largest number was {largest}')