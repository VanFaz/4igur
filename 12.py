#В порядке увеличения квадратичного отклонения среднего веса ASCII-кода символа строки от среднего веса ASCII-кода символа первой строки.
n = int(input())
a = []

for i in range(n):
    a.append(input())

def sr(x):
    s = 0
    for y in x:
        s += ord(y)
    return s / len(x)

p = sr(a[0])

def f(x):
    q = sr(x)
    return (q - p) ** 2

a.sort(key=f)

for x in a:
    print(x)