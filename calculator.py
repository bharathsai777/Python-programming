print("Name: Bharath Sai N")
print("Register Number: 1921260254")

# Two-number calculator
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
    print("Floor division:", a // b)
    print("Modulus:", a % b)
else:
    print("Division, floor division and modulus by zero are not possible")

print("Power:", a ** b)
# Five expressions to trace
print("\nExpressions")
print("2 + 3 * 4 =", 2 + 3 * 4)
print("(2 + 3) * 4 =", (2 + 3) * 4)
print("20 // 3 + 2 ** 3 =", 20 // 3 + 2 ** 3)
print("100 % 7 * 2 =", 100 % 7 * 2)
print("2 ** 3 ** 2 =", 2 ** 3 ** 2)

# Augmented assignment operators
print("\nAssignment operators")
x = 20
x += 5
print("After x += 5:", x)
x -= 10
print("After x -= 10:", x)
x *= 2
print("After x *= 2:", x)