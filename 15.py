#Дан целочисленный массив. Необходимо найти индекс минимального элемента.
n = int(input())
a = list(map(int, input().split()))

m = a[0]
k = 0

for i in range(1, n):
    if a[i] < m:
        m = a[i]
        k = i

print(k)