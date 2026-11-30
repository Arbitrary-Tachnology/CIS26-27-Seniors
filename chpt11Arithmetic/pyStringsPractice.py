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