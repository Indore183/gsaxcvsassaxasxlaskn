"""
N=int(input())
M=int(input())
A=int(input())
B=int(input())
print((N-A)*(M-B))
"""
a=int(input())
b=int(input())
c=int(input())
d=int(input())
if b == 0 or c == 0:
  if b == 0 and c != 0:
    print(a+1+d)
  if c == 0 and b != 0:
    print(a+1+d)
  if c == 0 and b == 0:
    print(0)
else:
  if abs(abs(b)-abs(c))==1 or (abs(abs(b)-abs(c))==2 and a+d>0) or abs(abs(b)-abs(c))==0:
    print(a+b+c+d)
  else:
    if a+d!=0:
      if a == 0:
        if c>b:
          print(a+d+b+b+2)
        if b>c:
          print(a+d+c+c+1)
        if b==c:
          print(a+d+c+c-1)
      if d == 0:
        if b>c:
          print(a+d+c+c+2)
        if c>b:
          print(a+d+b+b+1)
        if b==c:
          print(a+d+c+c-1)
    else:
      if b>c:
        print(c+c+1)
      if c>b:
        print(b+b+1)
      if b==c:
        print(c+c-1)
