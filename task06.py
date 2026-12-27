movie = input("введите название фильма: ")
minutes = int(input("введите длительность в минутах: "))

hours = minutes // 60
rem_minutes = minutes % 60

print()
print(f"Фильм: {movie}")
print(f"Продолжительность: {hours} ч. {rem_minutes} мин.")
