"""""""""""""""
1
try:
    n = int(input("Введите число"))
    print(n ** 2)
except ValueError:
    print("Введите целое число")


2
try:
    a = int(input("Введите число"))
    b = int(input("Введите число"))
    print(a / b)
except ValueError:
    print("Нужно ввести два целых числа")
except ZeroDivisionError:
    print("На ноль делить нельзя")

"""
3
days = ["понедельник", "вторник", "среда", "четверг","пятница", "суббота", "воскресенье"]

try:
    n = int(input("Введите номер дня"))
    if n < 1 or n > 7:
        raise IndexError
    print(days[n - 1])
except ValueError:
    print("Введите номер дня")
except IndexError:
    print("Нет такого дня")
finally:
    print("Проверка завершена")