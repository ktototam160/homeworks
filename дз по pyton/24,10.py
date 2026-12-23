"""""""""""""""""
1
a = int(input("Введите первое число"))
d = int(input("Введите второе число"))
z = 0      #сум 9
x = 0      #сум чёт
c = 0      #сум не чёт
v = 0      #сред 9
b = 0      #сред чёт
n = 0      #сред не чёт

for i in range(a, d):
    if i % 9 == 0:
        z += i
        v += 1
    if i % 2 == 0:
        x += i
        b += 1
    else:
        c += i
        n += 1

print("сума кратных 9",  z, "срдний", z / v)
print("сума чёт",  x, "срдний", x / b)
print("сума не чёт",  c, "срдний", c / n)



2
x = int(input("Введите длину линии"))
c = input("Введите символ")

for i in range(0, x):
    print(c)


3
while True:
    x = int(input("Введите число"))
    if x == 7:
        print("Good bye!")
        break
    if x > 0:
        print("Number is positive")
    elif x < 0:
        print("Number is negative")
    else:
        print("Number is equal to zero")


"""
4
