# Variables, Arithmetic, and importing Modules

# Demo 1 - variables and assignment
def demo1_variables():
    CAN_VOLUME = 0.355  # volume of a can in liters
    BOTTLE_VOLUME = 2.0  # volume of a bottle in liters

    cansPerPack = 6
    packVolume = cansPerPack * CAN_VOLUME
    print("Six-pack volume:", packVolume, "liters.")
    print("Two-liter bottle volume:", BOTTLE_VOLUME, "liters.")

demo1_variables()

# = means "is set to" or "gets"
lives = 3
print("Lives at start:", lives)
lives = lives + 2
print("After a power-up:", lives)

# ----------------------------
#Demo 3 - Operators and precedence (11.2)
# ----------------------------
print("\n\nOperartors and Precedence")
def demo3_operators():
    a = 10
    b = 4
    print("a + b / 2 =", a + b / 2)
    print("(a + b) / 2 =", (a + b) / 2)
    print("10 - 2 - 3 =", 10 - 2 - 3)
    print("7 + 4.0 =", 7 + 4.0)

    # powers
    print("10 * 2 ** 3 =", 10 * 2 ** 3) 
    print("2 ** 3 ** 2 =", 2 ** 3 ** 2)

    #compound interest: balance * (1 + rate/100) ** years
    balance = 1000.0
    rate = 5.0
    years = 10
    future = balance * (1 + rate/100) ** years
    print("Future value: ", future)

demo3_operators()


# Demo 4 - floor division and modulus
print("\n\nFloor Division and Modulus")
def demo4_floor_div_mod():
    print("17 / 5 =", 17 / 5)
    print("17 // 5 =", 17 )
    print("17 % 5 =", 17 % 5)

    screenMinutes = 437
    MINUTES_PER_HOUR = 60
    hours = screenMinutes // MINUTES_PER_HOUR
    minutes = screenMinutes % MINUTES_PER_HOUR
    print(hours, "hours and", minutes, "minutes.")

    # convert a video length in secons to minutes and seconds
    videoSeconds = 754
    videoMinutes = videoSeconds // 60
    remainingSeconds = videoSeconds % 60
    print(videoMinutes, "minutes and", remainingSeconds, "seconds.")

    #digit tricks
    n = 2026
    print("The last digit of", n, "is", n % 100)
    print("Without the last digit, it is", n // 10)
    print("Even? Remander is:", n % 2)

demo4_floor_div_mod()

# programming challenge
import math

radius = math.sqrt(50)
print(round(math.pi * radius ** 2, 2))

#d demo 5 - built-in functions, the math module, roundoff (11.1)
print("\n\nBuilt-in Functions, the math module, and roundoff (11.2)")

def demo5_functions():
    from math import sqrt, pi

    # built-in functions: no need to import
    print("abs(-42) =", abs(-42))
    print("round(3.14159) =", round(3.14159))
    print("round(3.14159, 3) =", round(3.14159, 3))
    print("52, 64, 37, 89, 34 =", max(52, 64, 37, 89, 34))
    print("52, 64, 37, 89, 34 =", min(52, 64, 37, 89, 34))

    #math module functions: need to import
    a=3
    b=4
    hypotenuse = sqrt(a**2 + b**2)
    print("hypotenuse =", hypotenuse)

    print("\n\nFind the area of a circle")
    radius = 2.5
    area = pi * radius ** 2
    print("Circle area:", round(area, 2))

    print("\n\nRoundoff error: binary can't store 4.35 exactly")
    price = 4.35
    quantity = 100
    total = price * quantity
    print("Total:", total)
    print("Rounded total:", round(total, 2))

demo5_functions()