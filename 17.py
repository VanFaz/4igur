#Дан целочисленный массив. Необходимо найти количество элементов между первым и последним минимальным.
n = int(input())
a = list(map(int, input().split()))

m = min(a)

f = -1
l = -1

for i in range(n):
    if a[i] == m:
        if f == -1:
            f = i
        l = i

print(l - f - 1)