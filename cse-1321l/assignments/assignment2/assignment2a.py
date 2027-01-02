# Class: CSE 1321L
# Assignment: 2A
# Rewritten: January 2027
#
# For this assignment I had to take an audio signal's loudness, a threshold, and a compression ratio, then calculate the output level after compression.

# Prompt user for loudness, threshold, and ratio
loudness = float(input('Enter input loudness (dB): '))
threshold = float(input('Enter threshold (dB): '))
select = int(input('''Select a ratio:
1 - 3:1
2 - 4:1
3 - 10:1
> '''))

# Set the ratio based on the user's choice
match select:
    case 1:
        compress = 3
        ratio = '3:1'
    case 2:
        compress = 4
        ratio = '4:1'
    case 3:
        compress = 10
        ratio = '10:1'
    case _:
        compress = 2
        ratio = '2:1'

# Calculate output level
if loudness > threshold:
    compressed = (loudness - threshold) / compress
    output_level = threshold + compressed
else:
    output_level = loudness

# Display the selected ratio and output level
print(f'You have selected the {ratio} ratio')
print(f'Output Level: {output_level} dB')