#1
"""
def is_valid_triangle(a,b,c):
    if a+b>c and b+c>a and c+a>b:
        return True
    else:
        return False
"""
#2
"""
def is_prime(num):
    col=0
    for i in range(2,num//2+1):
        if num%i==0:
            col+=1
    if col==0:
        return True
    else:
        return False
"""
#3
"""
def is_prime(num):
    col=0
    for i in range(2,num//2+1):
        if num%i==0:
            col+=1
    if col==0:
        return True
    else:
        return False
def get_next_prime(n):
    z=n+1
    x=False
    while x==False:
        x=(is_prime(z))
        z+=1
    return z-1
"""
#4
"""
def is_password_good(n):
    z=False
    x=False
    y=False
    if len(n)>=8:
        for i in range(len(n)):
            if ord(n[i]) in range(65,91):
                z=True
            elif ord(n[i]) in range(97,123):
                x=True
            elif ord(n[i]) in range(48,58):
                y=True
    if z==True and x==True and y==True:
        return True
    else:
        return False
"""
#5
"""
def is_one_away(a,b):
    z=0
    if len(a) == len(b):
        for i in range(len(a)):
            if a[i] == b[i]:
                z += 1
        if z+1==len(a):
            return True
        else:
            return False
    return False
a=input()
b=input()
print(is_one_away(a,b))
"""
#6
"""
def is_palindrome(a):
    ugu=0
    a=a.replace((","),'')
    a=a.replace((" "),'')
    a=a.replace(("."),'')
    a=a.replace(("!"),'')
    a=a.replace(("-"),'')
    a=a.replace(("?"),'')
    a=a.lower()
    for i in range(len(a)//2):
        if a[i] == a[-(i+1)]:
            ugu+=1
    if ugu == len(a)//2:
        return True
    else:
        return False
a=input()
print(is_palindrome(str(a)))
"""
#7
"""
def is_prime(num):
    col=0
    for i in range(2,num//2+1):
        if num%i==0:
            col+=1
    if col==0:
        return True
    else:
        return False

def is_palindrome(a):
    ugu=0
    a=a.replace((","),'')
    a=a.replace((" "),'')
    a=a.replace(("."),'')
    a=a.replace(("!"),'')
    a=a.replace(("-"),'')
    a=a.replace(("?"),'')
    a=a.lower()
    for i in range(len(a)//2):
        if a[i] == a[-(i+1)]:
            ugu+=1
    if ugu == len(a)//2:
        return True
    else:
        return False
def is_valid_rassword(r):
    a=''
    b=''
    c=''
    i=0
    while r[i]!=":":
        a+=str(r[i])
        i+=1
    i+=1
    while r[i]!=":":
        b+=str(r[i])
        i+=1
    i+=1
    while i!=len(r):
        c+=str(r[i])
        i+=1
    if is_palindrome(a) == True and is_prime(b) and c%2 == 0:
a=input()
print(is_valid_rassword(a))
"""
#8
"""
def is_correct_bracket(a):
    ugu=0
    if len(a)%2 ==0:
        for i in range(len(a)//2):
            if a[i] == "(" and a[-(i+1)] == ")":
                ugu+=1
        if ugu == len(a)//2:
            return True
        else:
            return False
    else:
        return False
a=input()
print(is_correct_bracket(a))
"""
