print("Name: Bharath Sai N")
print("Register Number: 1921260254")

# Five mixed expressions
print("\nMixed expressions")
print("10 + 5 * 2 - 3 =", 10 + 5 * 2 - 3)
print("(15 + 5) / 4 =", (15 + 5) / 4)
print("17 // 3 + 17 % 3 =", 17 // 3 + 17 % 3)
print("2 ** 3 + 4 * 2.5 =", 2 ** 3 + 4 * 2.5)
print("10 > 5 and 3 * 4 == 12 =", 10 > 5 and 3 * 4 == 12)

# Scholarship eligibility
print("\nScholarship eligibility")
marks = float(input("Enter marks: "))
attendance = float(input("Enter attendance: "))
answer = input("Any disciplinary issue? (True/False): ")
disciplinary_issue = answer.strip().lower() != "false"

if marks >= 80 and attendance >= 75 and not disciplinary_issue:
    print("Eligible")
else:
    print("Not Eligible")

# Subject membership
print("\nSubject membership")
subjects = ["Python", "DBMS", "Java", "Networks", "AI"]
subject = input("Enter a subject to search: ")

if subject in subjects:
    print(subject, "is in the list")
else:
    print(subject, "is not in the list")