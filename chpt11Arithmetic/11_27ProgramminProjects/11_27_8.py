# collect measurements 
height = float(input("Height of rectangle: "))
width = float(input("Width of rectangle: "))

from math import sqrt
#do the calculations
area = height * width
perimeter = 2 * (height + width)
diagonal = sqrt(height**2 + width**2)

#print
print("The area of the rectangle is:", area)
print("The perimeter of the rectangle is:", perimeter)
print("The diagonal of the rectangle is:", diagonal)
