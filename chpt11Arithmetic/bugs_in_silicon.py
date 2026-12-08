##
# Section 11.13 - Writing Simple Programs
# brief description
##
# ---- The Pentium FDIV test (1994) --------------------
# Mathematically, this is exactly 0
# correct processor gives 0, flawed Pentium returned 256
x = 4195835
y = 3145727

result = x - (x / y) * y
print("4195835 - (4195835 / 3145727) * 3145727 =", result)
print("Formatted to 2 places: ", result)

# Normal roundoff is NOT a hardware bug
# these tiny errors happen on every correct processsor, because most
# decimals have no exact binary form (see 11.2.1)
print("\n\nNormal roundoff is NOT a hardware bug")
print(0.1+0.2)
print("%.2f" % (0.1 + 0.2))
print(4.35 * 100)


# ---- Scale of the problem ---------
print("\n\nScale of the problem")
REPLACEMENT_COST = 4750000000
print("Intel's replacement cost: $%d" % REPLACEMENT_COST)
print("In Millions: $%.0f millions" % (REPLACEMENT_COST / 1000000))