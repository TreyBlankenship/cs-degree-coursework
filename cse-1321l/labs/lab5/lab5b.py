# Class: CSE 1321L
# Lab: 5B
# Rewritten: January 2027
#
# For this lab I had to use nested for loops to print a box, a right-facing right triangle and a left-facing right triangle based on a size the user enters.

# Prompt user for size of box and triangles
size = int(input('Please enter a value for the size: '))

# Display the box
print(f'This is the requested {size}x{size} box:')
for row in range(1, size + 1):
    for column in range(1, size + 1):
        print('*', end='')
    print()

# Display the right facing triangle
print(f'This is the requested right-facing {size}x{size} right-triangle:')
for row in range(1, size + 1):
    for column in range(1, row + 1):
        print('*', end='')
    print()

# Display the left facing triangle
print(f'This is the requested left-facing {size}x{size} right-triangle:')
for row in range(1, size + 1):
    for space in range(size, row, -1):
        print(' ', end='')
    for star in range(1, row + 1):
        print('*', end='')
    print()