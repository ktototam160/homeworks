""""
1
x = int(input("Введите число"))
if x > 0:
    print("Положительное")
elif x < 0:
    print("Отрицательное")
else:
    print("Ноль")

2
n = int(input("Введите целое число"))
if n % 2 == 0:
    print("Чётное")
else:
    print("Нечётное")

3
a = int(input("Первое число"))
b = int(input("Второе число"))
if a > b:
    print("Наибольшее", a)
elif b > a:
    print("Наибольшее", b)
else:
    print("Числа равны")


4
a = int(input("Первое число"))
b = int(input("Второе число"))
v = int(input("Третье число"))
if a >= b and a >= v:
    print("Наибольшее", a)
elif b >= v:
    print("Наибольшее", b)
else:
    print("Наибольшее", v)

5
a = int(input("Первое число"))
op = input("Операция (+, -, *, /)")
b = int(input("Второе число"))
if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    if b == 0:
        print("деление на ноль")
    else:
        print(a / b)
else:
    print("Неизвестная операция")

6
year = int(input("Введите год"))
if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print("Високосный")
else:
    print("Не високосный")

7
a = int(input("Сторона a"))
b = int(input("Сторона b"))
c = int(input("Сторона c"))
if a + b > c and a + c > b and b + c > a:
    print("Треугольник существует")
    if a == b == c:
        print("Равносторонний")
    elif a == b or b == c or a == c:
        print("Равнобедренный")
    else:
        print("Разносторонний")
else:
    print("Треугольник не существует")
"""
8
score = int(input("Введите баллы от 0 до 100"))
if score >= 90 and score <= 100:
    print("Отлично")
elif score >= 75 and score < 90:
    print("Хорошо")
elif score >= 60 and score < 75:
    print("Удовлетворительно")
elif score >= 0 and score < 60:
    print("Неудовлетворительно")
else:
    print("Ошибка")



