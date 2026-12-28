# Class: CSE 1321L
# Lab: 3B
# Rewritten: December 2026
#
# For this lab I had to create a GPA calculator that takes in grades for 4 classes and then outputs total hours, quality points, and GPA for the student.
# The GPA is calculated from 'quality points' A=4, B=3, C=2, D=1, F=0.


# Prompt the user for their course hours, grades, and calculate the course points
course1_hours = int(input('Course 1 hours: '))
course1_grade = int(input('Grade for course 1: '))
course1_points = course1_grade * course1_hours

course2_hours = int(input('Course 2 hours: '))
course2_grade = int(input('Grade for course 2: '))
course2_points = course2_grade * course2_hours

course3_hours = int(input('Course 3 hours: '))
course3_grade = int(input('Grade for course 3: '))
course3_points = course3_grade * course3_hours

course4_hours = int(input('Course 4 hours: '))
course4_grade = int(input('Grade for course 4: '))
course4_points = course4_grade * course4_hours

# Calculate total hours, total quality points, and GPA
total_hours = course1_hours + course2_hours + course3_hours + course4_hours
total_points = course1_points + course2_points + course3_points + course4_points
gpa = total_points / total_hours

# Output the total hours, total quality points, and GPA
print(f'Total hours: {total_hours}')
print(f'Total quality points: {total_points}')
print(f'Your GPA for this semester is {round(gpa, 2)}')