s = input()

a = s.split()
m = []

for i in range(len(a) - 2):
    x = a[i]
    y = a[i + 1]
    z = a[i + 2]

    if x.isdigit() and z.isdigit():
        if 1 <= len(x) <= 2 and len(z) == 4:
            m.append(x + ' ' + y + ' ' + z)

for x in m:
    print(x)