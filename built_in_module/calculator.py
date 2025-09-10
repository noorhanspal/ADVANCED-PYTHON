# file: calculator.py
import sys

if len(sys.argv) != 4:
    print("Usage: python calculator.py num1 num2 operator")
    sys.exit()

num1 = float(sys.argv[1])
num2 = float(sys.argv[2])
operator = sys.argv[3]

if operator == "+":
    print("Result:", num1 + num2)
elif operator == "-":
    print("Result:", num1 - num2)
elif operator == "*":
    print("Result:", num1 * num2)
elif operator == "/":
    print("Result:", num1 / num2)
else:
    print("Unknown operator")
