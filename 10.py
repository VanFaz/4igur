#Дан список строк с клавиатуры. Упорядочить по количеству слов в строке.
n = int(input())
a = []

for i in range(n):
    x = input()
    a.append(x)

def f(x):
    return len(x.split())

a.sort(key=f)

for x in a:
    print(x)