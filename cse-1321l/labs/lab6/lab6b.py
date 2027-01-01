# Class: CSE 1321L
# Lab: 6B
# Rewritten: January 2027
#
# For this lab I had to generate a random number from 1 to 100 and have the user keep guessing until they get it, telling them if each guess is too high or too low.

import random
random_number = random.randint(1, 100)
guess = 0

print('Guess the number I am thinking!')
while guess != random_number:
    guess = int(input('Enter any number between 1 and 100: '))
    if guess > random_number:
        print('Too high!')
    elif guess < random_number:
        print('Too low!')
    else:
        print(f'Correct! I was thinking of {random_number}')