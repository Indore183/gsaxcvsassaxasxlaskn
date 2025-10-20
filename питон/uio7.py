"""
b=[]
for y in "0123456789ABCDEFGHIJK":
    for x in "0123456789ABCDEFGHIJK":
        ch1=int(f"G2BA{y}I{x}{x}",21)
        ch2=int(f"G{x}4{y}DFI",21)
        if (ch1 + ch2)%7==0:
            b.append(x)
x=max(b)
y=6
ch1=int(f"G2BA{y}I{x}{x}",21)
ch2=int(f"G{x}4{y}DFI",21)
print((ch1 + ch2) / 7, x)
"""
"""
b=[]
for x in "0123456789ABC":
    ch1=int(f"615{x}483",13)
    ch2=int(f"85996{x}262",13)
    ch3=int(f"62421{x}",13)
    ch4=int(f"45{x}61584{x}",13)
    if (ch1 + ch2 + ch3 + ch4)%12==0:
        print((ch1 + ch2 + ch3 + ch4)//12, x)
"""
"""
a=[]
b=[]
for x in "0123456789ABCDEFG":
    ch1=int(f"819{x}6{x}32",17)
    ch2=int(f"45656925{x}",17)
    ch3=int(f"771377{x}1",17)
    if (ch1 + ch2 + ch3)%16==0:
        a.append(x)
        b.append((ch1 + ch2 + ch3)//16)
print(max(a), b[a.index(max(a))])
"""
"""
for x in "0123456789AB":
    ch1=int(f"591{x}8{x}8",12)
    ch2=int(f"522{x}1",12)
    ch3=int(f"8{x}6A{x}",12)
    ch4=int(f"7{x}762",12)
    if (ch1 + ch2 + ch3 + ch4)%11==0:
        print((ch1 + ch2 + ch3 + ch4)//11, x)
"""
"""
n=0
while n != 1:
    b=[]
    z=0
    sist = int(input())
    a= 4*625**1920+4*125**z-4*25**1940-3*5**1950-1960
    while a >= sist:
        a=a//sist
        b.append(a%sist)
    b.append(a)
    if a.count(0) == 1891:
        print(z)
        n=1
    else:
        z+=1
"""
"""
a=[]
b=[]
for x in "0123456789AB":
    ch1=int(f"9A87{x}21",12)
    ch2=int(f"2{x}68",14)
    ch3=int(f"1{x}2F4",16)
    if (ch1 + ch2 - ch3)%3==0:
        a.append(x)
        b.append((ch1 + ch2 - ch3)//3)
print(int(max(a), 12), b[a.index(max(a))])
"""
