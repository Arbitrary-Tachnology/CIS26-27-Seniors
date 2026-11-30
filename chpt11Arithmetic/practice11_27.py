#Write a program that displays the dimensions of a letter-size (8.5 × 11 inch) sheet of paper in millimeters. There are 25.4 millimeters per inch. Use constants and comments in your program.
# width in millimeters = 8.5 * 25.4 = 215.9
# height in millimeters = 11 * 25.4 = 279.4

#Constants
INCHES_TO_MM = 25.4

#Dimensions of letter-size paper in inches
width_in_inches = 8.5
height_in_inches = 11

#Convert dimensions to millimeters
width_in_mm = width_in_inches * INCHES_TO_MM
height_in_mm = height_in_inches * INCHES_TO_MM

#Display the dimensions in millimeters
print("Dimensions of letter-size paper in millimeters:")
print("Width:", width_in_mm, "mm")
print("Height:", height_in_mm, "mm")