#Прочитать список строк с клавиатуры. Упорядочить по длине строки.
n = int(input())
a = []

for i in range(n):
    x = input()
    a.append(x)

a.sort(key=len)

for x in a:
    print(x)