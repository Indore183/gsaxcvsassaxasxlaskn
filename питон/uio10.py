#0.1
"""
def suma(v):
    c=0
    for i in range(len(v)):
        c += int(v[i])
    return c
if suma(input())%2==0:
    print("чётное")
else:
    print("нечётное")
"""
#0.2 не понял что нужно сделать
#0.3
"""
def delit(d,b):
    a=d/b
    c=d%b
    return(a, c)
print(delit(int(input()),int(input())))
"""
#1
"""
def max_number(a,b,c):
    if a > b:
        if a > c:
            return a
        else:
            return c
    else:
        if b > c:
            return b
        else:
            return c
"""
#2
"""
def kolich_cifr(a):
    b=len(srt(a)))
    return b
"""
#3
"""
def min_delit(a,b):
    deliteli=[]
    if a < b:
        for i in range(a+1):
            if a % i == 0 and b % i == 0:
                deliteli.append(i)
    else:
        for i in range(b+1):
            if a % i == 0 and b % i == 0:
                deliteli.append(i)
    return min(deliteli)
"""
#4
"""
def min_krat(a,b):
    krat=[]
    for i in range (a,a*b+1):
        if i%a == 0 and i%b == 0:
            krat.append(i)
    return min(krat)
"""
#5
"""
def razvorot(a):
    s=str(a)[::-1]
    return s
"""
            
