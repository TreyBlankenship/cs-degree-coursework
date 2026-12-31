# Class: CSE 1321L
# Lab: 4B
# Rewritten: December 2026
#
# For this lab I had to prompt the user for a number, show them a menu, then use a MATCH statement to perform the calculation they selected.

# Prompt the user for a number
print('Welcome!')
num = float(input('Please input a number: '))

# Prompt the user for their selection
selection = int(input('''
What would you like to do with this number:
0) Get the additive inverse of the number
1) Get the reciprocal of the number
2) Square the number 
3) Cube the number 
4) Exit the program
'''))
print()

# Create MATCH statement
match selection:
    case 0:
        # Calculate additive inverse of number and display it
        additive_inverse = num * -1
        print(f'The additive inverse of {num} is {round(additive_inverse, 3)}')

    case 1 if num == 0:
        # Display error message if user is trying to divide by 0
        print('Cannot divide by 0!')
    case 1:
        # Calculate reciprocal of number and display it
        reciprocal = 1/num
        print(f'The reciprocal of {num} is {round(reciprocal, 3)}')

    case 2:
        # Calculate the square of number and display it
        squared = num ** 2
        print(f'The square of {num} is {round(squared, 3)}')

    case 3:
        # Calculate cubed of number and display it
        cubed = num ** 3
        print(f'The cube of {num} is {round(cubed, 3)}')

    case 4:
        # Display goodbye message
        print('Thank you, goodbye!')

    case _:
        # Display invalid option message
        print('Invalid option!')