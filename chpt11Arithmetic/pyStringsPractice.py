##
# Chapter 11.8 - 11.11
# Strings, Character values, Excape Sequences, and Unicode
##

# =========================
# Part 1 - String literals and length (11.8)
# =========================

print("----- Partt 1 - String literals and length (11.8) -----")
greeting = "Hello!"
reply = 'Hi there!'
message = 'He said "Hello"'
contraction = "It's Friday"

print(greeting)
print(reply)
print(message)
print(contraction)

print(len("World!"))
print(len("Harry"))
empty = ""
print(len(empty))
print(len(" "))

# ============
# Part 2 - Concatenation (+) and repetition (*)
# ============
print("\n----- Part 2 - conatenation (+) and repetition (*) -----")
firstName = "Paul"
lastName = "Vile"
print(firstName + " " + lastName)

equals = "=" * 30
print(equals)

print("Echo...." * 5)
print("ab" + "cd")
print("cat " + "dog")

# ============
# Part 3 - Converting between strings and numbers
# ============
print("\n----- Part 3 - Converting between strings and numbers -----")

agentID = 1729
name = "Agent " + str(agentID)
print(name)

team = str(49) + "ers"
print(team)

price = float("17.29")
count = int("42")
print(price + 1)
print(count + 135)
print(int(" 1729     "))
print(int("45") * float("1.5"))

print("Hwy " + str(72))

print("\nWhat if data was stored wrong?")
#print(int("x42"))
#print(float("17x29"))

#============
# Part 4 - Strings and characters: indexing
#============
print("\n----- Part 4 - Strings and characters: indexing -----")
# S h a y d e n
# 0 1 2 3 4 5 6
#name = "Shayden"
#name = input("Enter your first name: ")
#first = name[0]
#second = name[1]
#last = name[len(name) - 1]
#print("First letter: " + first + " Second letter: " + second + " Last letter: " + last)

#word = "Python"
word = input("Enter a word: ")
middle = word[len(word) // 2]
print(middle)

destination = "Eiffel Tower"
print(destination[0] + " " + destination[7])

name = "Ryan"
print(name[len(name) - 1])

#Unicode examples - CTRL + Command + Spacebar
print(chr(127930))
print(ord("⛄️"))
print(chr(9733))
print(ord("★"))