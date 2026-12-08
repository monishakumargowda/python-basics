print("STUDENT MANAGEMENT SYSTEM")

name = input("Enter student name: ")

marks = float(input("Enter student marks: "))

print("\n--- STUDENT DETAILS ---")
print("Name:", name)
print("Marks:", marks)

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")
