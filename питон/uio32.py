def abra(b):
    c="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    c=c[:b:]
    return c
#1 95306
"""
b=17
for x in abra(b):
    a=int(f"9759{x}", b)
    c=int(f"3{x}108", b)
    d= a+ c
    if (a+c)%11==0:
        print((a+c)//11)
        break
"""
#2 1213206
"""
b=27
for x in abra(b):
    a=int(f"123{x}24", b)
    c=int(f"135{x}78", b)
    d= a+ c
    if (a+c)%26==0:
        print((a+c)//26)
"""
#3 686
"""
b=15
c=17
for x in abra(b):
    a=int(f"123{x}5", b)
    for y in abra(c):
        d=int(f"67{y}9", c)
        if (a+d)%131==0:
            print((a+d)//131,x,y)
"""
#4 48704
"""
b=11
for x in abra(b):
    a=int(f"3364{x}", b)
    d=int(f"{x}7946", 12)
    c=int(f"55{x}87", 14)
    if a+d==c:
        print(a+b)
"""
#5 29843521463
"""
b=20
for x in abra(b)[::-1]:
    a=int(f"627{x}JB", b)
    d=int(f"H45I{x}5HIJ", b)
    c=int(f"4IDB49J{x}7", b)
    if (a+d+c)%19==0:
        print((a+d+c)//19)
        break
"""
#6 47594
"""
b=21
for x in abra(b):
    for y in abra(b):
        a=int(f"12{y}{x}9", b)
        d=int(f"36{y}99", b)
        if (a+d)%18==0:
            print((a+d)//18, x, y)
"""
#7 5321454
"""
for x in range(68):
    a=1*68**4 + 2*68**3 + 3*68**2 + x*68 + 5
    b=1*68**4 + x*68**3 + 2*68**2 + 3*68 + 3
    if (a+b)%12==0:
        print((a+b)//12)
"""
#8 43866
"""
for x in range(67):
    a=3*67**3 + x*67**2 + 2*67 + 1
    b= 1*67**3 + 7*67**2 + x*67 + 4
    if (a+b)%35==0:
        print((a+b)//35)
"""
#9 11
"""
x=2
while 1*x**2 + 3 != 9*(x+2) + 7:
    x+=1
print(x)
"""
#10 6
"""
x=2
while (2*x+1)*(x+3) != 3*x**2 + x +3:
    x+=1
print(x)
"""
#11
