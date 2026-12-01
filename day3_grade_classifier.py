
# Day 3 - Task 4: Grade Classifier

mark = int(input("Enter your mark: "))

if mark < 0 or mark > 100:
    print("Invalid marks")

elif mark >= 90:
    print("Grade A")

elif mark >= 80:
    print("Grade B")

elif mark >= 70:
    print("Grade C")

elif mark >= 60:
    print("Grade D")

else:
    print("Fail")
