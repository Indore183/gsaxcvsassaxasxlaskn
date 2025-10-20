z = str(input())
n = 0
l = str(n)
while n < len(z):
    m = z.count(l)
    if m >= 2:
        print("да")
        break
    n += 1
    l = str(n)
else:
    print("нет")
