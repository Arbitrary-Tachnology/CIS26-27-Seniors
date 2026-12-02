# senior badge builder
# this program builds a printable class badge from a few pieces of information
# not dealing with inputs, everything is hard coded for now


# --------------------------
# Step 1: Store the information in variables
# --------------------------
firstName = "Ryan"
lastName = "Vile"
gradYear = 2027
program = "Computer and Information Science"
motto = "Set your heart ablaze."
idText = "5320"

# ---------------------------
# Step 2 - build names with indexing, methods, and concatenation
# ---------------------------
fullName = firstName + " " + lastName
initials = firstName[0] + lastName[0]
lastLetter=lastName[len(lastName) - 1]

#Username: first initial + last name + last two digits of graduation year
# gradYear currently is an integer, so we need to convert it to a string first
yearText = str(gradYear)
username = (firstName[0] + lastName).lower() + yearText[2] + yearText[3]

# ---------------------------
# Step 3 - convert between strings and numbers
# ---------------------------
studentID = int(idText)
badgeNumber = studentID * 10 * 7
badgeLabel = "Badge #" + str(badgeNumber)

# ---------------------------
# step 4 - character codes with ord() and chr()
# ---------------------------
firstCode = ord(initials[0])
nextLetter = chr(firstCode + 1)
secretCode = chr(ord(initials[0]) + 3) + chr(ord(initials[1]) + 3)

# ---------------------------
# step 5 - print the badge
# ---------------------------
title = "🌟 Class of " + yearText + " 🌟"
border = "=" * (len(program) + 14)

print("\n\n")
print(border)
print(title.upper())
print(border + "\n")

print("Name:     " + fullName.upper())
print("Initials: " + initials + "   (last letter of last name: " + lastLetter + ")")
print("Username: " + username)
print("Program:  " + program)
print(badgeLabel)
print("Motto:    \"" + motto + "\"")
print(border)
print("Secret Code: " + secretCode + "\nCode for " + initials[0] + " is " + 
      str(firstCode) + " next letter is " + nextLetter)
print("Saved to C:\\Badges\\" + username + ".txt")
print("The star symbol has Unicode code " + str(ord("🌟")))
print("Name length: " + str(len(fullName)) + " characters (the space counts)")


print("\n\n")

