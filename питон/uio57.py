def am(a,b):
    alp="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    c=""
    while a > 0:
        c+=str(a%int(alp[b]))
        a=a//b
    return c[::-1]
#1 20
#2 yxzw
"""
a=[0,1]
for w in a:
    for y in a:
        for x in a:
            for z in a:
                if (not(x) or y) and (z == (not(w) or x)) and not(w):
                    print(y,x,z,w)
"""
#3 79
#4 11110
#5 71
"""
v=[]
for N in range(1,200):
    R=am(N,2)
    if N%2==0:
        R.replace("1","2")
        R.replace("2","11")
    else:
        R.replace("0","2")
        R.replace("2","00")
    if int(R,2)> 70:
        v.append(N)
print(min(v))
"""
#6 30
"""
from turtle import *
r=10
screensize(10000,10000)
tracer(0)
for i in range(5):
    fd(30*r);rt(90);fd(40*r);rt(90)
up()
fd(20*r);rt(90);fd(5*r);rt(90)
down()
for i in range(7):
    fd(10*r);rt(90)
up()
for x in range(-70,70):
    for y in range(-70,70):
        goto(x*r,y*r)
        dot(3,"red")
"""
#7 10
#8 3250
"""
n=0
a="012345"
a1="12345"
b="135"
for q in a1:
    for w in a:
        for e in a:
            for r in a:
                for t in a:
                    for y in a:
                        c=q+w+e+r+t+y
                        if c.count("0")==1:
                            if c.index("0") != 5:
                                if not(c[c.index("0")-1] in b) and not(c[c.index("0")+1] in b):
                                    n+=1
                            else:
                                if not(c[c.index("0")-1] in b):
                                    n+=1
print(n)
"""
#9 19613
"""
n=0
a=open("dado.txt")
for b in a:
    b=sorted(list(map(int,b.split())))
    us1=0
    us2=1
    if b[3] < b[0]+b[1]+b[2]:
        us1=1
        for i in b:
            if b.count(i)!=1:
                us2=0
    if us1 and us2:
        n+=1
print(n)
"""
#10
"""
-
"""
#11 137
#12 221111
"""
a="1"*2024
while "11111" in a or "222" in a:
    if "11111" in a:
        a=a.replace("11111","22",1)
    else:
        a=a.replace("222","2",1)
print(a)
"""
#13 1663
"""
from ipaddress import *
n=0
net=ip_network("204.16.168.0/255.255.248.0")
for ip in net:
    if f"{ip:b}".count("1")%5!=0:
        n+=1
print(n)
"""
#14 5768
"""
for x in range(5770):
    a=9**2025+9**1000-x
    a=am(a,9)
    if a.count("0") == 1026:
        print(x)
"""
#15 100
"""
for A in range(1000):
    if all((not(x%9==0) or not(x%6==0)) or (x+A>=100) for x in range(1000)):
        print(A)
"""
#16 165968
"""
import sys
sys.setrecursionlimit(1000000)
sys.set_int_max_str_digits(1000000) 
def F(n):
    if n > 1:
        return n * F(n-1)
    else:
        return n
print((F(2024)/F(2023))+F(2025)/F(2023)/25)
"""










