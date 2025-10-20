"""
for chislo in range(321654,654321+1):
    a=[]
    for delit in range(2,int(chislo/2+1)):
        if chislo % delit == 0 and delit % 2 == 1:
            a.append(delit)
    if len(a) >= 70:
        print(chislo,max(a))
"""
"""
for chislo in range(33333,55555+1):
    a=[]
    summa=0
    chisstr = str(chislo)
    for i in range(len(chisstr)):
        summa += int(chisstr[i])
    for delit in range(2,int(chislo/2+1)):
        if chislo % delit == 0:
            a.append(delit)
    if len(a) == 0 and summa > 35:
        print(chislo,summa)
"""
