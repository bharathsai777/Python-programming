import math

def rectangle_area(length, breadth):
    return length * breadth

def circle_area(radius):
    return math.pi * radius ** 2

def rectangle_perimeter(length, breadth):
    return 2 * (length + breadth)

def student_details(name, department, register_number):
    print("Name:", name)
    print("Department:", department)
    print("Register Number:", register_number)

# Test set 1
print("Test set 1")
student_details("Bharath Sai N", "INFORMATION TECHNOLOGY", "1921260254")
print("Rectangle area:", rectangle_area(10, 5))
print("Rectangle perimeter:", rectangle_perimeter(10, 5))
print("Circle area:", round(circle_area(7), 2))

# Test set 2
print("\nTest set 2")
student_details("ASHWIN", "CSE", "000000000")
print("Rectangle area:", rectangle_area(8, 3))
print("Rectangle perimeter:", rectangle_perimeter(8, 3))
print("Circle area:", round(circle_area(3.5), 2))