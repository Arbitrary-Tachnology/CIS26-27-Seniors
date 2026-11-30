##
# Section 11.4 Practce: Combining Assignment and Arithmetic
# Each shortcut operator updates a variable using its current value

# Basic idea ------------------------------
total = 10
cans = 4
total+=cans
print("total after += cans:", total)

total*=2
print("total after *= 2:", total)

#-------count by one-------------------------
count = 0
count+=1
count+=1
count+=1
count+=1
count+=1
count+=1
print("count =", count)


# ---------- realisitc use: a running total (shopping cart) ----------------
cartTotal = 0.0
cartTotal += 3.49 #notebook
cartTotal += 12.99 #usb drive
cartTotal += 1.25 #pencil
print("Your cart total today is: $", str(round(cartTotal, 2)))

