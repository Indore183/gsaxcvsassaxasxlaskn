#1
"""
a=input()
def cifre(a):
    a=a[::-1]
    for i in range(len(a)-1):
        print(a[i])
    return a[-1]
print(cifre(a))
"""
#2
"""
a=input()
def cifre(a):
    for i in range(len(a)-1):
        print(a[i])
    return a[-1]
print(cifre(a))
"""
#3
"""
a=int(input())
def deliteli(a):
    b=[]
    for i in range(1,a//2+1):
        if a % i == 0:
            b.append(i)
    b.append(a%10)
    return b
print(deliteli(a))
"""
#4
"""
a=int(input())
def rim(a):
    b=["","I","II","III","IV","V","VI","VIII","IX"]
    c=str("X"*(a//10))
    c=c+str(b[a%10])
    return c
print(rim(a))
"""
#5
"""
a=int(input())
def eightchis(a):
    b=''
    if a < 8**10:
        while a > 8:
            b+=str(a%8)
            a=a//8
        b+=str(a)
    return b[::-1]
print(eightchis(a))
"""
#6
"""
a=int(input())
def sixteenchis(a):
    b=''
    c="0123456789ABCDEF"
    if a < 2**16:
        while a > 16:
            b+=str(c[a%16])
            a=a//16
        b+=str(c[a])
    return b[::-1]
print(sixteenchis(a))
"""
#7
"""
a=int(input())
def line(a):
    return("-"*a)
print(line(a))
"""
#8
"""
a=int(input())
def line(a):
    print("*"*a)
    for i in range(a-2):
        print("*"+" "*(a-2)+"*")
    return("*"*a)
print(line(a))
"""
