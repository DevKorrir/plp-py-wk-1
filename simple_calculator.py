# 1. Collect User Input
# We use input() to get the data as strings first
first_input = input("Enter the first number: ")
second_input = input("Enter the second number: ")
operation = input("Choose an operation (+, -, *, /): ")

# 2. Convert Data Types (Casting)
# We must convert the input strings to numbers (floats) to do math.
# 'float' is used instead of 'int' so we can handle decimals (like 5.5).
num1 = float(first_input)
num2 = float(second_input)

# 3. Perform the Operation using Conditional Logic
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    # Check for division by zero to prevent a crash
    if num2 == 0:
        result = "Error! Cannot divide by zero."
    else:
        result = num1 / num2
else:
    result = "Invalid Operation"

# 4. Print the Result
# We verify if the result is a number before printing the math format
if result == "Invalid Operation" or result == "Error! Cannot divide by zero.":
    print(result)
else:
    # We use an f-string (f"...") to insert variables directly into the text
    print(f"{num1} {operation} {num2} = {result}")