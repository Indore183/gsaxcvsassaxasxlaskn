from turtle import *
tracer(0)
screensize(10000,10000)
r=10
#1
"""
for f in range(70):
    fd(8*10);rt(30)
"""
#2
"""
for f in range(2):
    rt(120);fd(7*r)
rt(300)
for i in range(2):
    rt(120);fd(7*r)
"""
#3
"""
rt(315)
for f in range(7):
    fd(16*r);rt(45);fd(8*r);rt(135)
"""
#4
"""
for f in range(2):
    fd(9*r);rt(90);fd(15*r);rt(90)
up()
fd(12*r);rt(90)
down()
for i in range(2):
    fd(6*r);rt(90);fd(12*r);rt(90)
"""
#5
"""
for f in range(6):
    fd(25*r);rt(120)
up()
fd(20*r);lt(90);bk(5*r)
down()
for i in range(2):
    fd(20*r);lt(90);fd(10*r);lt(90)
"""
#6
"""
for f in range(2):
    fd(24*r);rt(90);fd(16*r);rt(90)
up()
fd(10*r);rt(90);fd(8*r);lt(90)
down()
for i in range(2):
    fd(15*r);rt(90);fd(28*r);rt(90)
"""
#7
"""
for f in range(4):
    fd(10*r);rt(270)
up()
fd(3*r);rt(270);fd(5*r);rt(90)
down()
for i in range(2):
    fd(10*r);rt(270);fd(12*r);rt(270)
"""
#8
"""
for f in range(2):
    fd(5*r);rt(90);fd(15*r);rt(90)
up()
bk(7*r);rt(90);fd(12*r);lt(90)
down()
for i in range(2):
    fd(65*r);rt(90);fd(120*r);rt(90)
"""
#9
"""
for f in range(2):
    fd(7*10);rt(90);fd(7*r);rt(90)
up()
fd(6*r);rt(90);fd(6*r);lt(90)
"""
#10
"""
for f in range(4):
    fd(19*r);rt(90);fd(30*r);rt(90)
up()
fd(2*r);rt(90);fd(8*r);lt(90)
down()
for i in range(4):
    fd(193*r);rt(90);fd(97*r);rt(90)
"""
#11
"""
for f in range(8):
    for i in range(4):
        fd(5*r);rt(30);fd(6*r);rt(150)
    rt(60)
"""
#12
"""
for f in range(2):
    fd(24*r);rt(90);fd(10*r);rt(90)
fd(3*r);lt(90);fd(13*r);rt(90)
for i in range(2):
    fd(9*r);rt(90);fd(32*r);rt(90)
"""
up()
update()
for x in range(-100,100):
    for y in range(-100,100):
        goto(x*r,y*r)
        dot(3,"red")

