#Дан целочисленный массив и отрезок a..b. Необходимо найти количество элементов, значение которых принадлежит этому отрезку.
n = int(input())
x = list(map(int, input().split()))
a, b = map(int, input().split())

k = 0

for i in range(n):
    if a <= x[i] <= b:
        k += 1

print(k)