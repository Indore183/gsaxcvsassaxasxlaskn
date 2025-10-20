#из 10 степени в другую

chis10=int(input())
sistem=int(input())
a=[]
while chis10 >= sistem:
    a.append(chis10%sistem)
    chis10 = chis10 // sistem
a.append(chis10)
a=a[::-1]
print(a)

#из степени в 10
"""
chis=[]
dlina=int(input())
for v in range(dlina):
    chis.append(str(input()))
system=int(input())
a=0
for i in range(len(chis)):
    a+= int(chis[i])*(system**(len(chis)-i-1))
print(a)
"""
