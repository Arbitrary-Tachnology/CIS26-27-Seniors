##
# section 11.12 - input and output, part2: formatted output
##

price = 1.215962441314554
quantity = 24
item = "Soda"

#--- unformatted vs. formatted output ------------
print("\n\n")
print("Unformatted:", price)
print("Formatted:   %.2f" % price)

# --- field width: right justified in 10 characters -------
print("[%10.2f]" % price)

# --- the three basic specifiers: %s, %d, and %f -------
print("%d" % quantity)
print("%f" % price)
print("%s" % item)

# --- specifier cheat sheet (brakets show the field)
print("[%5d]" % 24)
print("[%05d]" % 24)
print("[%+5d]" % 24)
print("[%9s]" % "Price:")
print("[%-9s]" % "Price:")
print("[%d%%]" % 50)

# --- several values at once: use parantheses, matched left to right -------
total = quantity * 1.25
print("Quantity: %d  Total: %10.2f" % (quantity, total))

# ---- a neat table: left- justify labels, right-justify numbers -----
print("\n\n")
print("%-10s %10d" % ("Quantity:", 24))
print("%-10s %10.2f" % ("Price:", 17.29))


# formatting also fixes roundoff display issues (common error 11.2.1)
print("%2f" % (4.35 * 100))
print("%.2f" % (4.25 * 100))