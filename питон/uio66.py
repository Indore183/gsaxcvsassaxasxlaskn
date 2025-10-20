"""
def a(a,b):
    c=""
    while a > 0:
        c+=str(a%b)
        a=a//b
    return c[::-1]
"""
"""
a="1"*81
while "111" in a or "88888" in a:
    if "111" in a:
        a=a.replace("111", "88", 1)
    else:
        a=a.replace("88888","8",1)
print(a)
"""
'''
n=0
from ipaddress import *
net=ip_network("172.16.192.0/255.255.192.0",0)
for i in net:
    i=str(i)
    i=list(map(int, i.split(".")))
    c=0
    for b in i:
        c+= bin(b).count("1")
    if c%5!=0:
        n+=1
print(n)
'''
"""
c=[]
for x in range(1,2030):
    i=7**170 + 7**100 - x
    i=a(i,7)
    c.append(i.count("0"))
for n in range(1,2030):
    if c[n] == max(c):
        print(n)
"""
"""
def b(x,A):
    return (x%A==0) or ((60<=x<=80) <= (not(x%22==0)))
for a in range(1,1000):
    if all(b(x,a) for x in range(10000)):
        print(a)
"""
"""
from sys import *
setrecursionlimit(100000)
def F(n):
    if n == 1:
        return 1
    else:
        return (n-1)*F(n-1)
print((F(2024)+2*F(2023))/F(2022))
"""
n=0
c=[]
d=[]
m=[]
a=open("dado.txt")
for i in a:
    c.append(int(i))
    if int(i)%32==0:
        d.append(int(i))
for i in range(len(c)-1):
    if (c[i]<0 or c[i+1]<0) and c[i]+c[i+1] < sum(d):
        n+=1
        m.append(c[i]+c[i+1])
print(n, max(m))






