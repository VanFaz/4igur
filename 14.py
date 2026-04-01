#В порядке квадратичного отклонения дисперсии максимального среднего веса ASCII-кода тройки символов в строке от максимального среднего веса ASCII-кода тройки символов в первой строке.
n = int(input())
a = []

for i in range(n):
    a.append(input())

def mx(x):
    if len(x) == 0:
        return 0

    if len(x) < 3:
        s = 0
        for c in x:
            s += ord(c)
        return s / len(x)

    m = 0

    for i in range(len(x) - 2):
        s = 0
        s += ord(x[i])
        s += ord(x[i + 1])
        s += ord(x[i + 2])
        z = s / 3

        if i == 0 or z > m:
            m = z

    return m

p = mx(a[0])

def f(x):
    return (mx(x) - p) ** 2

a.sort(key=f)

for x in a:
    print(x)