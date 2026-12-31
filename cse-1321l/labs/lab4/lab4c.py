# Class: CSE 1321L
# Lab: 4C
# Rewritten: December 2026
#
# For this lab I had to prompt the user for the three sides of a triangle, verify they form a valid triangle, then use nested IF/ELIF/ELSE statements to determine what type of triangle it is.

# Prompt the user for the 3 sides of the triangle
side1 = float(input('Enter the first side of the triangle: '))
side2 = float(input('Enter the second side of the triangle: '))
side3 = float(input('Enter the third side of the triangle: '))

if side1 <= 0 or side2 <= 0 or side3 <= 0:
    print('Invalid input. All sides must be greater than 0.')
else:
    if side1 + side2 <= side3 or side1 + side3 <= side2 or side2 + side3 <= side1:
        print('The sides do not form a valid triangle.')
    elif side1 == side2 and side1 == side3:
        print('The triangle is an equilateral triangle.')
    elif side1 == side2 or side1 == side3 or side2 == side3:
        print('The triangle is an isosceles triangle.')
    else:
        print('The triangle is a scalene triangle.')