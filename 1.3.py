def nod(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# 3. Делитель числа, взаимно простой с цифрами(?) данного числа
def f3(a):
    a = abs(a)
    r = -1
    for x in range(1, a + 1):
        if a % x == 0:
            ok = True
            b = a
            while b > 0:
                c = b % 10
                if c != 0 and nod(x, c) != 1:
                    ok = False
                    break
                b //= 10
            if ok:
                r = x
    return r

n = int(input("Введите число: "))
print("3:", f3(n))