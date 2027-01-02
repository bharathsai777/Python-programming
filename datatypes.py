values = [100, 45.67, """Python""", False, [10, 20, 30], 3.14, """2026""", True]

print("Name: Bharath Sai N")
print("Register Number: YOUR_REGISTER_NUMBER")

for value in values:
    print(repr(value), "->", type(value))