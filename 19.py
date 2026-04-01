#Для двух введенных списков L1 и L2 построить новый список, состоящий из элементов, встречающихся только в одном из этих списков и не повторяющихся в них.
n1 = int(input())
l1 = list(map(int, input().split()))

n2 = int(input())
l2 = list(map(int, input().split()))

a = []

for x in l1:
    if x not in l2 and x not in a:
        a.append(x)

for x in l2:
    if x not in l1 and x not in a:
        a.append(x)

print(a)