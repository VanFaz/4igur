#В порядке увеличения разницы между количеством сочетаний «гласная-согласная» и «согласная-гласная» в строке.
n = int(input())
a = []

for i in range(n):
    a.append(input())

g = 'aeiouyAEIOUY'

def f(x):
    s1 = 0
    s2 = 0

    for i in range(len(x) - 1):
        a1 = x[i]
        a2 = x[i + 1]

        if a1.isalpha() and a2.isalpha():
            if a1 in g and a2 not in g:
                s1 += 1
            if a1 not in g and a2 in g:
                s2 += 1

    return abs(s1 - s2)

a.sort(key=f)

for x in a:
    print(x)