##
#  Section 11.7 Worked Example: Computing Travel Time
##
#  Section 11.7 Worked Example: Computing Travel Time
#  A robot drives along a road (fast), then cuts straight across rocky
#  terrain (slow) to reach an item. Compute the total travel time.
#
#  HAND CALCULATION (dx = 10 km, dy = 3 km, l1 = 6 km, s1 = 5 km/h, s2 = 2 km/h):
#    Segment 1 time   = 6/5=1.2 hours = 1 hour and 12 minutes
#    Segment 2 length = 4**2 + 3**2 = c**2, c=5
#    Segment 2 time   = 5/2=2.5 hours = 2 hours and 30 minutes
#    Total time       = 3 hours and 42 minutes
#
from math import sqrt

# Short hand-calculation names (dx, s1...) become DESCRIPTIVE names in code.
dx = float(input("What is the distance of the first road?"))
dy = float(input("What is the distance of the second road?"))
l1 = float(input("How much of the first road do you drive?"))
s1 = float(input("How fast do you go in the first road (in km/h)"))
s2 = float(input("How fast do you go in the second road (in km/h)"))




l1Time = l1 / s1
l2=sqrt((dx-l1)**2 + dy**2)
l2Time=l2/s2
totalTime=l1Time+l2Time

print("Total time is", totalTime, "hours.")


# ---------------------------------------------------------------
# TRY IT
#  1. Run with 10, 3, 6, 5, 2.  Does the program match the hand value 3.7?
#  2. By hand: what if the robot drives 8 km on the road instead of 6?
#     (Hint: segment 2 becomes a 2-3 right triangle.) Then check it.
#  3. Rewrite the import as "import math". What else must change?
# ---------------------------------------------------------------