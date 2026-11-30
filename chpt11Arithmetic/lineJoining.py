#
#section 11.5 Practice: Joining Lines
# splitting long statements across multiple lines
#

from math import sqrt

a=1
b=-3
c=2

#---implicit joining: break the line inside parentheses,--
#this is the preferred way to split long statements
x1 = ((-b + sqrt(b**2 - 4*a*c))
    / (2*a))
print("x1 (parentheses)=", x1)

#---explicit joining: use a backslash to break the line-----
#works, but nothing can follow the backslash on the same line
x2 = (-b - sqrt(b**2 - 4*a*c)) \
    / (2*a)
print("x2 (backslash)=", x2)
