#1
"""
a=input()
b=a[a.index(" ")+1]
n=a[::-1]
c=n[n.index(" ")-1]
v=''
for i in range (a.index(" ")+1):
    v+=a[i]
print(b,'. ',c,'. ',v, sep='')
"""
#2
"""
a=input()
a+="/"
b=''
i=0
for m in range(a.count("/")):
    while a[i]!="/":
        b+=a[i]
        i+=1
    print(b)
    i+=1
    b=''
"""
#3
"""
a=input()
b=input()
c=input()
a=a.replace(b,c)
print(a)
"""
a=input()
b=input()
c=input()
for i in range((len(a)-len(b))+2):
    if a[i]==b[0]:
        z = True
        for n in range(len(b)+1):
            if a[i+n] != b[n]:
                z = False
        if z == True:
            a=a[i]+c+a[i+len(b)]
print(a)
