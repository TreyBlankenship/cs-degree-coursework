# Class: CSE 1321L
# Lab: 6C
# Rewritten: January 2027
#
# For this lab I had to use nested for loops to print a number pyramid based on how many rows the user enters, and keep asking until they enter 0.

rows = -1
while rows != 0:
    rows = int(input('Enter Number for Rows or 0 to quit: '))
    for row in range(1, rows + 1):
        for column in range(rows - row, 0, -1):
            print(' ', end='')
        for down in range(row, 0, -1):
            print(down, end='')
        for up in range(2, row + 1):
            print(up, end='')
        print()