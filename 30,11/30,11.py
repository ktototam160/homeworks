""""""""""
1
def text1():
    print("Don't compare yourself with anyone in this world..."
    "if you do so, you are insulting yourself.")


text1()


2
def x(a, b):
    for i in range(a, b):
        if i % 2 == 0:
            print(i, end=' ')

x(1, 10)


4
def s(a, b, c, d, e):
    return min(a, b, c, d, e)

print(s(7, 2, 9, 4, 5))



5
def x(a, b):
    if a > b:
        a, b = b, a
                
    c = 1
    for i in range(a, b):
        c *= i
    return c

print(x(10, 1))   
"""


6
def x(a):
    b = list(a)
    c = 0
    for i in b:
        if i != "-":
            c += 1
            return c

print(x("1234567890"))