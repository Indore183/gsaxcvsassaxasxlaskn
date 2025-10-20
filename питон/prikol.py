def f(x,y):
    a=0
    b=str(x)[::-1]
    for i in range(len(b)):
        a+=int(b[i])*y**i
    return a
y=1
while y!=0:
    x=int(input())
    y=int(input())
    print(f(x,y))
        
