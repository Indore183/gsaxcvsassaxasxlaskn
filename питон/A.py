a = str(input())
v = a + ' '
b = 0
c = ''
for i in range(len(v)):
    if v[i] != ' ':
        c += v[i]
    else:
        break
print(c)

