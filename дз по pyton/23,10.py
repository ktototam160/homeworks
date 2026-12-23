""""
1
x = int(input("Начало диапазона"))
c = int(input("Конец диапазона"))
for n in range(x, c):
    if n % 7 == 0:
        print(n)
"""

2
x = int(input("Начало диапазона"))
c = int(input("Конец диапазона"))
v = 0
for i in range(x, c):
    print(i, end=' ')
print(" ")
for i in range(c, x, -1):
    print(i, end=" ")
print(" ")
for i in range(x, c):
    if i % 7 == 0:
        print(i, end=" ")
print(" ")
for i in range(x, c):
    if i % 5 == 0:
        v += 1
print(v)


3
x = int(input("Начало диапазона"))
c = int(input("Конец диапазона"))

for i in range(x, c):
    if i % 3 == 0 and i % 5 == 0:
        print("Fizz Buzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)