# Class: CSE 1321L
# Lab: 6A
# Rewritten: January 2027
#
# For this lab I had to use nested for loops and repeated addition to build a calculator that does multiplication and exponentiation without using * or **.

# Create the loop that will run until exited
option = 0
while option != 3:
    # Prompt the user for their choice
    option = int(input('''Multiplication and Exponent Calculator
Choose option 1 for Multiplication
Choose option 2 for Exponentiation
Choose option 3 to Exit
'''))
    print()

    match option:
        # Create multiplication loop
        case 1:
            # Prompt user for 2 numbers to multiply and calculate
            operand1 = int(input('Enter an operand: '))
            operand2 = int(input('Enter the other operand: '))
            total = 0
            for num in range(1, abs(operand2) + 1):
                total += operand1
            if operand2 < 0:
                total = -total
            print(f'{operand1} x {operand2} = {total}')
            print()

        # Create exponent loop
        case 2:
            # Prompt user for the base and the exponent and calculate
            base = int(input('Enter the base: '))
            exponent = int(input('Enter the exponent: '))
            total = 0
            if exponent == 0:
                print(f'{base}^({exponent}) = 1')
            else:
                temp_base = 1
                subtotal = 0
                for exp in range(1, exponent + 1):
                    for times in range(1, abs(base) + 1):
                        subtotal += temp_base
                    total = subtotal
                    subtotal = 0
                    temp_base = total
                if base < 0 and exponent % 2 != 0:
                    total = -total
                print(f'{base}^({exponent}) = {total}')
            print()

        case 3:
            print('Closing the Calculator...')

        case _:
            print('Invalid Choice')
            print()