##
#  
#  Plans drone delivery trips from a warehouse to a customer and reports
#  the straight-line distance, number of trips, total distance flown,
#  and total time (flying + loading).
#
#  PART A - HAND CALCULATION  (3 km east, 4 km north, 40 km/h, 7 packages, 2 per trip)
#   Segment 1 distance = 3 km
#   Segment 2 distance = 4 km
#   Total distance = 3 + 4 = 7 km
#  time per trip = 7 / 40 = 0.175 hours = 10.5 minutes
#   Trips = 7 / 2 = 3.5 -> round up to 4
#   Total distance flown = 4 * 7 = 28 km
#  loading time = 4 * 0.5 = 2 minutes = 0.033 hours
#  Total time = 4 * 0.175 + 0.033 = 0.733 hours = 44 minutes
#
#  Import style: "import math" - writing math.sqrt and math.ceil makes it
#  clear to any reader which module each function comes from.
import math

segment1Distance = float(input("How far east is the customer?"))
segment2Distance = float(input("How far north is the customer?"))
totalDistance = segment1Distance + segment2Distance
speed = float(input("How fast does the drone fly (in km/h)?"))
timePerTrip = totalDistance / speed
numPackages = int(input("How many packages are being delivered?"))
PACKAGES_PER_TRIP = 2
numTrips = math.ceil(numPackages / PACKAGES_PER_TRIP)
loadingTime = numTrips * 0.5 / 60
totalTime = numTrips * timePerTrip + loadingTime

print("Total delivery time is", totalTime, "hours.")