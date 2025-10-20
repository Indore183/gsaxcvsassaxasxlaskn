a=["В","З","Г","Л","Я","Д"]
n=[]
coun=0
for b1 in a:
    n.append(b1)
    for b2 in a:
        n.append(b2)
        for b3 in a:
            n.append(b3)
            for b4 in a:
                n.append(b4)
                if n.count("З") == (1 or 2):
                    coun+=1
                n=[]
print(coun)
