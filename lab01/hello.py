name = input("Введите ваше имя: ")
birth_year = int(input("Введите ваш год рождения: "))
from datetime import date
current_year = date.today().year
age = current_year - birth_year
print(f"Привет, {name}! Вам {age} лет.")