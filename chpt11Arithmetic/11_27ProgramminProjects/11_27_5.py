#get the numbers
num1 = int(input("What is the first integer: "))
num2 = int(input("What is the second integer: "))

#do the math
sum = num1 + num2
difference = num1 - num2
product = num1 * num2
average = (num1 + num2) / 2
distance = abs(difference)
maximum = max(num1, num2)
minimum = min(num1, num2)

#print it out unaligned
print("The sum is:%14d" % sum)
print("The difference is:%7d" % difference)
print("The product is:%10d" % product)
print("The average is:         %.2f" % average)
print("The distance is:%9d" % distance)
print("The maximum is:%10d" % maximum)
print("The minimum is:%10d" % minimum)