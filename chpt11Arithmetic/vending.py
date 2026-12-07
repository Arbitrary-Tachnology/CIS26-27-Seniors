##
# Section 11.13 - Writing Simple Programs
# Vending machine that gives change in dollar coins and quarters.
#
# The 7-step process
#   1. Understand the problem: inputs = bill value, item price; outputs = dollar coins, quarters
#   2. Work an example by hand: $5 bill, $2.25 item --> $2.75 change
#            --> 275 pennies --> 2 dollar coins, 75 left --> 3 quarters
#   3. Pseudocode:
#       change due = 100 x bill value - item price in pennies
#       dollar coins = change due // 100
#       change due = changed due % 100
#       quarters = change due //25
#   4. Variables and constants: all integers (we use // and %)
#   5 turn pseudocode into Python
#   6. Add input and output
#   7. Put it together, test with hand example
#   First test case: 5 and 225
#   Second test case: 10 and 850
#   Third test case: 25 and 2225

print("\n\n========= Vending Machine Application =========")
# Constants
PENNIES_PER_DOLLAR = 100
PENNIES_PER_QUARTER = 25

# Input
billValue = int(input("Enter bill value(1 = $1 bill, 5 = $5 dollar bill, etc.):"))
itemPrice = int(input("Enter item price in pennies;"))

# Computations
changeDue = PENNIES_PER_DOLLAR * billValue - itemPrice
dollarCoins = changeDue // PENNIES_PER_DOLLAR
changeDue = changeDue % PENNIES_PER_DOLLAR
quarters = changeDue // PENNIES_PER_QUARTER

# Output
print("Dollar coins: %6d" % dollarCoins)
print("Quarters:     %6d" % quarters)
print("===============================================")
