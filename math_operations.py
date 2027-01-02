
import math

# Function to calculate factorial
def factorial(n):
    return math.factorial(n)


# List of five numbers
numbers = [10, 20, 30, 40, 50]

# Display list statistics
print("Numbers:", numbers)
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))
print("Length:", len(numbers))

# Using math.sqrt()
number = 25
print("\nSquare root of", number, ":", math.sqrt(number))

# Using math.factorial()
num = 5
print("Factorial of", num, ":", math.factorial(num))

# Using math.pi
print("Value of Pi:", math.pi)

# Using user-defined factorial function
print("Factorial using function:", factorial(5))