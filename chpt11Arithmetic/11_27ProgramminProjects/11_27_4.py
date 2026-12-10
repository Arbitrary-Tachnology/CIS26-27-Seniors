#get the numbers
num1 = int(input("What is the first integer: "))
num2 = int(input("What is the second integer: "))

#do all the math
sum = num1 + num2
difference = num1 - num2
product = num1 * num2
average = (num1 + num2) / 2
distance = abs(difference)
maximum = max(num1, num2)
minimum = min(num1, num2)

#print it out (unaligned)
print("The sum is:", sum)
print("The difference is:", difference)
print("The product is:", product)
print("The average is:", average)
print("The distance is:", distance)
print("The maximum is:", maximum)
print("The minimum is:", minimum)