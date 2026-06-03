# CAX-154 ALAB-351.2 Part 2: User Interaction and Input

 # 1. Ask the user to input two numbers. Repeat ask if the user enters something that is not a number.
num1 = input("Enter the first number: ")
while num1.isalpha():
    num1 = input("Enter the first number: ")
if num1.isdigit():
    num1 = int(num1)
else:
    num1 = float(num1)

num2 = input("Enter the second number: ")
while num2.isalpha():
    num2 = input("Enter the second number: ")
if num2.isdigit():
    num2 = int(num2)
else:
    num2 = float(num2)

# 2. Ask the user to choose an operation
operation = input("Choose an operation (+, -, *, /): ")
while operation not in ['+', '-', '*', '/']:
    operation = input("Choose an operation (+, -, *, /): ")

# 3. Perform the chosen operation on the two numbers
if operation == '+':
    result = num1 + num2
elif operation == '-':
    result = num1 - num2
elif operation == '*':
    result = round(num1 * num2, max(len(str(num1).split(".")[1]) if "." in str(num1) else 0, len(str(num2).split(".")[1]) if "." in str(num2) else 0))
elif operation == '/':
    if num2 != 0:
        result = round(num1 / num2, 10)
    else:
        result = "Error: Division by zero is not allowed."
# 4. Print the result in a user-friendly way
print(num1, operation, num2, "=", result)