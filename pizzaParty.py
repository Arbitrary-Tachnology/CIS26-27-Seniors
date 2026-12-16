# # Name: Ryan Vile
# # This is the Pizza Party Planner Project. It will calculate the number of slices needed for a set number of guests, will calculate the costs of the pizzas, and will calculate the change needed.


# ## Testing
# # number of guests is 23, slices per person is 3, 8 slices per pizza, 12.99 per pizza, sales tax is 8%, pays with 140
# # slices of pizza needed is 3 * 23 = 69
# # number of pizzas needed 69/8 = 8.625 = 9
# # extra slices 72-69=3
# # total price before sales tax 9*12.99=116.91
# # tax is 116.91x0.08=9.35
# # total price with sales tax 116.91*1.08=126.26
# # difference for change 140-126.26 = 13.74 (in cents 1374)
# # how to get it broken up 1374 // 100 = 13 dollars --- 1374 % 100 = 74 cents total --- 74 // 25 = 3 quarters --- 74 - 50 = 24 cents remaining --- 24 // 2 = 2 --- 24 - 20 = 4 cents remaining --- 13 dollars, 3 quarters, 2 dimes, 4 pennies

# ## testing #2
# # number of guests is 8, slices per person is 4, 8 slices per pizza, 15.99 per pizza, sales tax is 8%, pays with 200
# # slices of pizza needed is 4 * 8 = 32
# # number of pizzas needed 32/8 = 4
# # extra slices 32-32=0
# # total price before sales tax 4*15.99=63.96
# # tax is 63.96x0.08=5.12
# # total price with sales tax 63.96*1.08=69.08
# # difference for change 200 - 69.08 = 130.92 (in cents 13092)
# # how to get it broken up 13092 // 100 = 130 dollars --- 13092 % 100 = 92 cents total --- 92 // 25 = 3 quarters ---17 // 10 = 1 --- 7 // 5 = 1 --- 130 dollars, 3 quarters, 1 dime, 1 nickel, 2 pennies

import math
# variables
SLICES_PER_PIZZA = 8
TAX_RATE = 0.08
organizer_name = input("Name of Organizer: ")
totalGuests = int(input("Number of Guests: "))
slicesPerGuest = int(input("Slices per Guest: "))
pricePerPizza = float(input("Price per Pizza: "))
cashPaid = int(input("Cash Paid (In whole dollars): "))

# # calculations
totalSlices = totalGuests * slicesPerGuest
pizzasToOrder = (totalSlices + SLICES_PER_PIZZA - 1) // SLICES_PER_PIZZA
leftoverSlices = pizzasToOrder*SLICES_PER_PIZZA-totalSlices
subtotal = pricePerPizza * pizzasToOrder
subtotalInCents = round(subtotal*100)
tax=subtotal*TAX_RATE
taxInCents=round(tax*100)
totalCost = subtotal + tax
totalInCents = round(totalCost*100)

changeNeeded = cashPaid - totalCost
changeInCents = round(changeNeeded*100)
dollarsReturned = changeInCents // 100
remainingChange = changeInCents % 100
quartersReturned = remainingChange // 25
remainingChange = remainingChange % 25
dimesReturned = remainingChange // 10
remainingChange = remainingChange % 10
nickelsReturned = remainingChange // 5
remainingChange = remainingChange % 5
penniesReturned = remainingChange

# #reciept
print("\n\n")
print("Organizer Name: " + organizer_name)
print("Number of Guests:", totalGuests)
print("Slices per Guest:", slicesPerGuest)
print("Price per Pizza $%0.2f" % pricePerPizza)
print("Cash Paid (Whole Dollars): $", cashPaid)

print("PIZZA PARTY PLAN FOR " + organizer_name.upper())
print("="*35)
print("Guests: %27d" % totalGuests)
print("Slices Needed: %20d" % totalSlices)
print("Pizzas to Order: %18d" % pizzasToOrder)
print("Leftover Slices: %18d" %leftoverSlices)
print("-"*35)
print("Subtotal: %25.2f" % subtotal)
print("Tax: %30.2f" % tax)
print("TOTAL: %28.2f" % totalCost)
print("Paid: %29.2f" % cashPaid)
print("Change: %27.2f" % changeNeeded)
print("Give back:", dollarsReturned, "dollars,", quartersReturned, "quarters,", dimesReturned, "dimes,", nickelsReturned, "nickels,", penniesReturned, "pennies")

# Question 1: Total...|.126.26|
# Question 2: It is safer to work in cents than dollars because trying to figure out the more complex changes, like nickels and quarters, without having to take specifically the decimal. If we have everything using one consistant number, it's easier to follow.
# Question 3: (totalSlices + 7) // 8 always rounds up because 7 is one less than 8, so if its not a number thats already divisable by 8, it'll put it over the closest number divisible by 8, causing the floor divide to bring it down. If the number is devisible by 8, it will not put it over the next one, causing it to just move down.
# Question 3 (prints): 69: 9, 72: 9, 73: 10
# Question 4: (don't know how to draw in python yet)
# Question 5: It is different because the Pentium chip was a fault of the computer programming, meanwhile the Python printing is because binary can't identify certain numbers.