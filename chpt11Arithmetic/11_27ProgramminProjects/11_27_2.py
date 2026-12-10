#put the demensions in inches
LETTER_SIZE_WIDTH_INCH = 8.5
LETTER_SIZE_HEIGHT_INCH = 11

#perimeter calculation
perimeter = 2 * (LETTER_SIZE_HEIGHT_INCH + LETTER_SIZE_WIDTH_INCH)

#diagonal (import sqrt)
from math import sqrt

diagonal = sqrt(LETTER_SIZE_WIDTH_INCH**2 + LETTER_SIZE_HEIGHT_INCH**2)

print("The perimeter is", perimeter, "inches")
print("The diagonal is", diagonal, "inches")