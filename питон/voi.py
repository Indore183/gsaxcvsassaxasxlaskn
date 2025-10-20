def ab(a,b,c):
    D = b**2-4*a*c
    x1 = (-b+(D**(1/2)))/(2*a)
    x2 = (-b-(D**(1/2)))/(2*a)
    return x1**2+x2**2



for a in range(-10000,10000):
    for b in range(-10000,10000):
        if ab(1,5*a,5*b)==ab(1,5*b,5*a) and a != b:
            print(a+b)
    
