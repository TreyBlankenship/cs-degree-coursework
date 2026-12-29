# Class: CSE 1321L
# Assignment: 1A
# Rewritten: December 2026
#
# For this assignment I had to take a users requested number of servings and preferred cheese. Then I had to output the recipe for that many servings.

# Prompt the user for how many servings and what type of cheese.
servings = int(input('How many servings of Owl-A-Ronis?: '))
cheese = input('What type of cheese?: ')
print()
print('Generating recipe...')
print()

# Calculate ingredients
cups_of_owlaronis = .5 * servings
cups_of_water = .5 * servings
salt = 1 * servings
cups_of_cheese = .25 * servings
milk = 1 * servings

# Print the recipe
print('Recipe:')
print('1. In a pot add:')
# There are 8 spaces
print(f'        - {cups_of_owlaronis} cup of Owl-A-Ronis')
print(f'        - {cups_of_water} cup of water')
print(f'        - {salt} pinch of salt')
print('2. Boil the pasta in water for about 6 to 8 minutes')
print('3. Drain excess water')
print(f'4. Shred {cups_of_cheese} cup of {cheese} cheese')
print(f'5. Pour {milk} splash of Milk into the pot')
print(f'6. Add the shredded {cheese} cheese into the pot')
print('7. Stir well until creamy')