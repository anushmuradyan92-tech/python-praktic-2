candies = int(input("количество конфет: "))
students = int(input("количество студентов: "))

per_student = candies // students
leftover = candies % students

print()
print(f"каждый студент получит: {per_student} конфет")
print(f"останется конфет: {leftover}")
