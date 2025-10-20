z = str(input())
z = z + " "
n = 0
m = 0
v = 0
while n + 1 < len(z):
    if z[n] == z[n+1]:
        print("Да")
        break
    n += 1
else:
    print("нет")
