# CAX-154 ALAB-351.2 Part 1: Python Basics and Output

# Introduce myself
name = "Michael Maderich"
age = 44
height = 1.60
print("Hello, my name is", name, "and I am", age, "years old. My height is", height, "meters.")
# Output what age I will be in 5 years
age += 5
print("In 5 years, I will be", age, "years old.")

# Calculate the area of a rectangle
width = 5.5
height = 2
# Output the area of the rectangle using width times height
print("\nThe area of a", width, "x", height, "rectangle is", round(width * height, 2), end=".\n")

# Demonstrate arithmetic operators and string concatenation
a = 7
b = 3.2
print("\na is", a, "and b is", b)
print("The sum of a and b is " + str(a + b))
print("The product of a and b is " + str(round(a * b, 1))) # Use round() to eliminate float errors
print("The difference of a and b is " + str(a - b))
print("The quotient of a and b is " + str(a / b))
print("The integer division of a and b is " + str(a // b))