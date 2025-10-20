z = str(input())
g = len(z)
b = int(z)
n = 0
r = 0
while n < g:
    n += 1
    r = r + (b % 10)
    b = b // 10
print(r)
