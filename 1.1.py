def nod(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# 1. Количество чисел, взаимно простых с заданным
def f1(a):
    k = 0
    for x in range(1, a + 1):
        if nod(a, x) == 1:
            k += 1
    return k

n = int(input("Введите число: "))
print("1:", f1(n))