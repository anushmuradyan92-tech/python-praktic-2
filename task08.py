num = int(input("Введите число: "))

first = num // 100
second = (num // 10) % 10
third = num % 10
total = first + second + third

print()
print(f"Первая цифра: {first}")
print(f"Вторая цифра: {second}")
print(f"Третья цифра: {third}")
print(f"Сумма цифр: {total}")
