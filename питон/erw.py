#0
'''
for chis in range(100806, 100950+1):
    delitel = [1,chis]
    for delit in range(2, int(chis**0.5)+1):
        if chis % delit == 0 and (not delit in delitel):
            delitel.append(delit)
            if not chis//delit in delitel:
                delitel.append(chis//delit)
    delitel.sort()
    if len(delitel)==6:
        print(delitel[-2], delitel[-3])
'''
#0.1
'''
delit = 0
coldelit = 0
sumcifr = 0
for chis in range(3159, 31584+1):
    coldelit=0
    delit=0
    while i <=chis:
        delit = delit + 1
        if chis % i == 0:
            coldelit= coldelit + 1
    if coldelit == 2:
        k = str(chis)
        for g in range(k):
            f+=int(k[g])
print(sumcifr)
'''
#1
"""
kolich = 0
delitel = 18
delimoe = 500001
while kolich < 5:
    if delitel != 8 and delimoe % delitel == 0:
        kolich += 1
        print(delimoe, delitel)
        delimoe+=1
        delitel=18
    else:
        delitel+=10
        if delitel >= delimoe:
            delimoe += 1
            delitel = 18
"""
#2
"""
for chis in range(164700, 164752+1):
    delitel = [1,chis]
    for delit in range(2, int(chis**0.5)+1):
        if chis % delit == 0 and (not delit in delitel):
            delitel.append(delit)
            if not chis//delit in delitel:
                delitel.append(chis//delit)
    delitel.sort()
    if len(delitel)==6:
        print(delitel[-2], delitel[-3])
"""
#3
"""
for chis in range(81234, 134689+1):
    delitel = [1,chis]
    for delit in range(2, int(chis**0.5)+1):
        if chis % delit == 0 and (not delit in delitel):
            delitel.append(delit)
            if not chis//delit in delitel:
                delitel.append(chis//delit)
    delitel.sort()
    if len(delitel)==5:
        print(delitel[-2], delitel[-3], delitel[-4])
"""
#4
kolich = 0
delitel = 37
delimoe = 650001
pr=[1]
while kolich < 4:
    for de in range(2, int(delimoe**0.5)+1):
        a =0
        if delimoe % de == 0:
            i = 0
            while i <= de//2:
                i += 1
                if de % i == 0:
                    a += 1
            if a == 1:
                pr.append(de)
    if int(sum(pr) / len(pr)) % 37 == 0:
        print(delimoe, pr)
        delimoe += 1
        pr = [1]
                
"""
nomer=0
for chis in range(194441, 196500+1):
    coldelit=0
    delit=93
    nomer+=1
    while delit <=chis:
        delit = delit + 100
        if chis % delit == 0:
            coldelit= coldelit + 1
    if coldelit == 2:
        print(chis, nomer)
        coldelit = 0
"""
