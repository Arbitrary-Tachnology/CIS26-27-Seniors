##
# section 11.12 - input and output, part1: user input
##

#---example 1: reading text ------------
print("\n\n")
first = input("Enter your first name: ")
second = input("Enter your best friend's name: ")

initials = first[0] + "&" + second[0]
print("Initials: " + initials)


#-- Example 2: reading an integer (two-step) ------------
userInput = input("How many bottles are you buying? ")
bottles = int(userInput)

#-- Example 3: reading an integer (one-step) ------------
price = float(input("How much does each bottle cost? "))

totalCost = bottles * price
print("Total cost: $" + str(totalCost))

#--- Example 4: why conversion matters ------------
a = input("Enter a number: ")
b = input("Enter another number: ")
print("Without conversion, the sum is: " + a + b)
print("After converting: ", int(a) + int(b))