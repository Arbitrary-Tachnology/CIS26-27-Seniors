#get the radius
radius = float(input("What is radius: "))

from math import pi
#do the calculations
areaOfCircle = pi * (radius**2)
perimeterOfCircle = 2 * pi * radius
volumeOfSphere = (4/3) * pi * (radius**3)

#print results
print("The area of the circle is:", areaOfCircle)
print("The perimeter of the circle is:", perimeterOfCircle)
print("The volume of the sphere is", volumeOfSphere)

