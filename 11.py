# В порядке увеличения среднего веса ASCII-кода символа строки.
n = int(input())
a = []

for i in range(n):
    x = input()
    a.append(x)

def f(x):
    s = 0
    for c in x:
        s += ord(c)
    return s / len(x)

a.sort(key=f)

for x in a:
    print(x)