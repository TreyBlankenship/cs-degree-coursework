# Class: CSE 1321L
# Assignment: 1C
# Rewritten: December 2026
#
# For this assignment I had to prompt the user for the sample rate, buffer size, and track duration, then calculate the total number of samples and output how many full buffers were processed and how many samples were left over.

# Prompt the user for sample rate, buffer size, and track length
sample_rate = int(input('Enter Sample Rate (in Hz): '))
buffer_size = int(input('Enter Buffer Size: '))
track_length = int(input('Enter track length (in seconds): '))

# Calculate the number of buffers and leftover samples
total_samples = sample_rate * track_length
full_buffers = total_samples // buffer_size
leftover_samples = total_samples % buffer_size

# Output number of full buffers and leftover samples
print(f'Processed {full_buffers} full buffers with {leftover_samples} leftover samples.')