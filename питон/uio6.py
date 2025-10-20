#1
"""
kolich=0
a="0246"
b="357"
for ch1 in a:
    for ch2 in b:
        for ch3 in a:
            for ch4 in b:
                for ch5 in a:
                    kolich+=1
for ch1 in b:
    for ch2 in a:
        for ch3 in b:
            for ch4 in a:
                for ch5 in b:
                    kolich+=1
print(kolich)
"""
#2
"""
kolich=0
a="BCDF"
b="ABCDEF"
for ch1 in a:
    for ch2 in b:
        for ch3 in b:
            for ch4 in b:
                for ch5 in b:
                    for ch6 in a:
                        kolich+=1
print(kolich)
"""
#3
"""
kolich=0
a="13579BDF"
b="02468ACE"
for ch1 in a:
    for ch2 in b:
        for ch3 in a:
            kolich+=1
for ch1 in b:
    for ch2 in a:
        for ch3 in b:
            kolich+=1
print(kolich)
"""
#4
"""
slovo="ЕКМОПРТЬЮ"
kolich=0
aall=[]
for ch1 in slovo:
    for ch2 in slovo:
        for ch3 in slovo:
            for ch4 in slovo:
                for ch5 in slovo:
                    kolich+=1
                    kombin=ch1+ch2+ch3+ch4+ch5
                    if ch1 != "Ь" and kombin.count("К") == 2 and kolich%2==0:
                        aall.append(kolich)
print(max(aall))
"""
#5
"""
slovo="АГМНСТУ"
kolich=0
aall=[]
for ch1 in slovo:
    for ch2 in slovo:
        for ch3 in slovo:
            for ch4 in slovo:
                for ch5 in slovo:
                    for ch6 in slovo:
                        kolich+=1
                        kombin=ch1+ch2+ch3+ch4+ch5
                        if ch1 != "У" and kombin.count("М") == 2 and kombin.count("Г") <= 1:
                            aall.append(kolich)
print(max(aall))
"""
#6
"""
slovo="ЬРПЛЕА"
kolich=0
kolich1=0
aall=[]
for ch1 in slovo:
    for ch2 in slovo:
        for ch3 in slovo:
            for ch4 in slovo:
                for ch5 in slovo:
                    kolich+=1
                    if ch5 == "Ь":
                        kolich1+=1
                    if kolich == 387:
                        print(kolich1)
                        break
"""
#7
"""
kolich=0
a="01245789AB"
b="369"
for ch1 in a:
    for ch2 in b:
        for ch3 in a:
            for ch4 in b:
                for ch5 in a:
                    for ch6 in b:
                        for ch7 in a:
                            kolich+=1
for ch1 in b:
    for ch2 in a:
        for ch3 in b:
            for ch4 in a:
                for ch5 in b:
                    for ch6 in a:
                        for ch7 in b:
                            kolich+=1                            
print(kolich)
"""
