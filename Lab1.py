age = 16
height = 1.80
name = "Дмитро"
is_student = True
grades = [90, 85, 78, 92]
year = 2025
unique_numbers = {1, 2, 3, 3, 2}
numbers_range = range(1, 6)
city = "Луцьк"
birth_date = (8, 11, 2008)

variables = [age, height, name, is_student, grades, year, unique_numbers, numbers_range, city, birth_date]

for var in variables:
    print(f"Значення: {var}, Тип: {type(var)}")
