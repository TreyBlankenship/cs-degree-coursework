# Class: CSE 1321L
# Assignment: 2B
# Rewritten: January 2027
#
# For this assignment I had to build an airline kiosk that runs in an infinite while loop, asks if the passenger is a preferred member, and calculates their checked bag fees.

print('[Owl Airlines - Checked Bag Kiosk]')
while True:
    member = ''
    checking_bags = ''
    number_of_bags = 0
    fee = 0
    member = input('Are you a Hooty Hoo Preferred Member? (Y/N): ')
    if member.lower() == 'y':
        print('''Welcome, and thank you for being a Hooty Hoo Preferred Member
As a perk for being awesome, your first 2 checked bags are free
Additional bags are $35.00 each
''')
    else:
        print('''Checked Bag rates:
- First Checked bag: $35.00
- Second Checked bag: $50.00
- Third+ Checked bag: $150.00 each
''')
    checking_bags = input('Are you checking any bags? (Y/N): ')
    if checking_bags.lower() == 'y':
        number_of_bags = int(input('How many bags are you checking in?: '))
        print()
        if member.lower() == 'y':
            print('As a Hooty Hoo Preferred Member your first 2 bags are complimentary.')
            if number_of_bags > 2:
                fee = (number_of_bags - 2) * 35
        else:
            match number_of_bags:
                case 0:
                    continue
                case 1:
                    fee = 35
                case 2:
                    fee = 85
                case _:
                    fee = 85 + ((number_of_bags - 2) * 150)
    if fee > 0:
        print(f'Checked Bag fees to pay: ${fee:.2f}')
    if member.lower() == 'y':
        if checking_bags.lower() == 'y':
            print()
        print('Have a safe flight and thank you for being a Hooty Hoo Preferred Member')
    print()