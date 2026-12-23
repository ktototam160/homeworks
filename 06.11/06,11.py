
import random
""""""""""
cc = [random.randint(-10, 10) for _ in range(16)]
print(cc)
x = 0   #сум отрриц
c = 0   #сум чёт
v = 0   #сум не чёт
n = 0   #vyj; 3
max = 0   
min = 0
for i in cc:
    if i < 0:
        x += i

for i in cc:
    if i % 2 == 0:
        c += i
    elif i % 2 != 0:
        v += i

for i in cc:
    if i < min:
        min = i
    if i > max:
        max = i

for i in cc:
    if i % 3 == 0:
        n * i

print("Сумму отрицательных чисел", x)
print("Сумму четных чисел", c)
print("Сумму нечетных чисел", v)
print("Произведение элементов между минимальным и максимальным элементом", min*max)
print("Произведение элементов с индексами кратными 3", n)


"""
2
cc = [random.randint(-10, 10) for _ in range(16)]
c = [n for n in cc if n % 2 == 0]
x = [n for n in cc if n % 2 != 0]
v = [n for n in cc if n < 0]
n = [n for n in cc if n > 0]

print("четных чисел", c)
print("нечетных чисел", x)
print("отрицательных чисел", v)
print("Положительные числа", n)