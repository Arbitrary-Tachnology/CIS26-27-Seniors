#get measurement in meters
distanceInMeters = float(input("Distance in meters: "))

#convert measurements
distanceInMiles = distanceInMeters/1609
distanceInFeet = distanceInMeters * 3.281
distanceInInches = distanceInMeters * 39.37

#print results
print("The distance is aproxametly: %.3f" % distanceInMiles, "miles.")
print("The distance is aproxametly:", distanceInFeet, "feet")
print("The distance is aproxametly:", distanceInInches, "inches")