# 2. Сумма цифр числа, делящихся на 3
def f2(a):
    s = 0
    a = abs(a)
    while a > 0:
        x = a % 10
        if x % 3 == 0:
            s += x
        a //= 10
    return s

n = int(input("Введите число: "))
print("2:", f2(n))