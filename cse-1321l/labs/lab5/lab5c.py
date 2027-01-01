# Class: CSE 1321L
# Lab: 5C
# Rewritten: January 2027
#
# For this lab I had to use a while loop to keep asking the user for input until they enter "please".

stop = 'please'
word = ''

while word != stop:
    word = input('If you would like to stop this program, say "please": ')
print('Program complete')