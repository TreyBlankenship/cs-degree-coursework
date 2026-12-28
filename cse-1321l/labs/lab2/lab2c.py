# Class: CSE 1321L
# Lab: 2C
# Rewritten: December 2026
#
# For this assignment I had to take a user input for height and width of a rectangle then calculate and output the area and perimeter.

# Ask the user for height and width
width = int(input('Enter a width: '))
height = int(input('Enter a height: '))

# Output the area and perimeter
print(f'The area is {height * width}')
print(f'The perimeter is {2 * (height + width)}')