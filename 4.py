# Exercise 4: Simple calculator using function

def calculate(num1, num2, operator):
    if operator == "+":
        return num1 + num2
    if operator == "-":
        return num1 - num2
    if operator == "*":
        return num1 * num2
    if operator == "/":
        if num2 == 0:
            return "Cannot divide by zero"
        return num1 / num2

    return "Invalid operator"


first_number = float(input("Enter first number: "))
second_number = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

result = calculate(first_number, second_number, operator)
print("Result:", result)