## Ryan Vile, 12/2/2026, 

#store the data
agentFirst = "Shirakami"
agentLast = "Fubuki"
agentNumber = 84
clearanceText = "2"
missionCity = "Tokyo"
missionNote = "Perform in " + missionCity + " for the residents who are fans of the virtual idol Shirakami Fubuki in " + missionCity + "."
unicodeSymbol = "🦊"


# store the title and make the banner
title = "TOP SECRET AGENT DOSSIER"
border = "#" * (len(title) + 4)

print(border)
print("# " + title + " #")
print(border)

# codename and email
agentNumberText = str(agentNumber)
codename = agentLast.upper() + "-" + agentNumberText
email = (agentFirst + "." + agentLast).lower() + "@agency.gov"

# print agent initials, last letter of last name, and middle letter of codename
initials = agentFirst[0] + agentLast[0]
lastLetters = agentFirst[-1] + agentLast[-1]
middleLetters = codename[len(codename)//2]
print("Agent initials: " + initials)
print("Agent last letter: " + lastLetters)
print("Agent codename middle letter: " + middleLetters)

# increase clearance level and print the change
clearanceLevel = int(clearanceText)
clearanceLevelIncreased = clearanceLevel + 1
print("Clearance level increased from " + str(clearanceLevel) + " to " + str(clearanceLevelIncreased))

# encrypt initials and print the result
print(ord(initials[0]))
print(ord(initials[1]))
encryptedInitial1 = chr(ord(initials[0]) + 1)
encryptedInitial2 = chr(ord(initials[1]) + 1)
print(encryptedInitial1 + encryptedInitial2)

# replace every instance of missionCity in missionNote with "[REDACTED]"
missionNoteRedacted = missionNote.replace(missionCity, "[REDACTED]")
print(missionNoteRedacted)

#print quote from agents handler
print("Handler says: \"Ya-Be!\"")

#print file path to the agent's dossier
print("File:     C:\\Agency\\Dossiers\\" + codename + ".txt")

# use \n to print two lines with only one print statement
print("Status:   Active\nReview:   Completed")

# print unicode symbol on either side of the word CLASSIFIED (include the code from ord()) and print border again
print(unicodeSymbol + " CLASSIFIED " + unicodeSymbol + " (Symbol Code: " + str(ord(unicodeSymbol)) + ")")
print(border)