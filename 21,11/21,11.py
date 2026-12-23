1
x = input("Введите текст")
c = input("Введите зарезервированные слова через пробел").split()
for i in c:
    x = x.replace(i, i.upper())

print("Изменённый текст", x)
2
v = input("Введите текст")

cam = 0
for i in v:
    if i in ".!?":
        cam += 1
print("Количество предложений", cam)