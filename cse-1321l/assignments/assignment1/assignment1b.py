# Class: CSE 1321L
# Assignment: 1B
# Rewritten: December 2026
#
# For this assignment I had to prompt the user for the temperature in Fahrenheit, then convert it to Celsius, and finally calculating the speed of sound.

# Ask the user for the temperature in Fahrenheit
fahrenheit = float(input('Enter temperature (F): '))

# Convert Fahrenheit to Celsius
celsius = (fahrenheit - 32) * (5 / 9)

# Calculate the speed of sound
speed_of_sound = 331 + 0.6 * celsius

# Display speed of sound
print(f'Sound travels at: {speed_of_sound} ms')