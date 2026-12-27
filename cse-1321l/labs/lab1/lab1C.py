# Class: CSE 1321L
# Lab: 1C
# Rewritten: December 2026
#
# Takes 2 user inputs and calculates miles per hour.
# This assignment has a logic error that had to be found and corrected. Orginally in line 20 it would multiply the miles and gallons rather than dividing

#============================ Program Lab1C.py ============================ 

# Program Lab1C.py 

# Demonstrate the use of the input function to read numeric data. 

# Calculates fuel efficiency based on values entered by the user. 

miles = input ("Enter the number of miles: ") 

gallons = input ("Enter the gallons of fuel used: ") 

mpg = int (miles) / float (gallons) 

print ("Miles Per Gallon: " + str (mpg)) 