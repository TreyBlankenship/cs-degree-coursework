# Class: CSE 1321L
# Lab: 3C
# Rewritten: December 2026
#
# For this lab I had to take user input for number of each type of sandwhich, output how many of each, then calculate total cooking time and output it.

# Take the user input for number of each sandwhich
small = int(input('Enter the number of small sandwiches: '))
medium = int(input('Enter the number of medium sandwiches: '))
large = int(input('Enter the number of large sandwiches: '))
xl = int(input('Enter the number of extra-large sandwiches: '))
print()

# Output the total number of each sandwhich
print(f"You've entered {small} small sandwiches.")
print(f"You've entered {medium} medium sandwiches.")
print(f"You've entered {large} large sandwiches.")
print(f"You've entered {xl} extra-large sandwiches.")
print()

# Calculate total time to cook all the sandwhiches
small_time = small * 30
medium_time = medium * 60
large_time = large * 75
xl_time = xl * 135

total_seconds = small_time + medium_time + large_time + xl_time
minutes = int(total_seconds / 60)
seconds = int(total_seconds % 60)

# Output total cooking time
print(f'Total cooking time is {minutes} minutes and {seconds} seconds.')