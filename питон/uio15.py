#1
"""
numbers = [8, 9, 10, 11]
numbers[1]=17
for i in range(4,7):
    numbers.append(i)
numbers.pop(0)
numbers.extend(numbers)
numbers.insert(3, 25)
print(numbers)
"""
#2
"""
a=input()
a=a.split(" ")
b=max(a)
c=min(a)
a[a.index(min(a))]=b
a[a.index(max(a))]=c
for i in range(len(a)-1):
    print(a[i]+' ', end="")
print(a[-1])
"""
#3
"""
a=input()
b=a.split(" ")
c=b.count("A") + b.count("the") + b.count("An") + b.count("The") + b.count("a") + b.count("an")
print(c)
"""
#4
"""
a=input()
b=a[1::]
n=int(b)
for i in range(n):
    b=input()
    if b.count("#") != 0:
        b=b[:b.index("#"):]
    while b[-1] == " ":
        b = b[:-1:]
    print(b)
"""
#5
"""
a=input()
b=a.split(" ")
a=sorted(b)
c=a[::-1]
for i in range(len(a)):
    print(a[i]+' ', end="")
for i in range(len(a)):
    print(c[i]+' ', end="")
"""
