import turtle as t
t.clear()
#Drawing moon
t.bgcolor("black")
t.up()
t.goto(0,-390)
t.down()
t.color("white")
t.begin_fill()
t.circle(390)
t.end_fill()

t.up()
t.goto(75,-250)
t.down()
t.color("black")
t.begin_fill()
t.circle(350)
t.end_fill()

#writing Ramadan Kareem

t.up()
t.goto(75,25)
t.down()
t.color("gold")
style=("Gabriola",125,"bold")
t.write("Ramadan",font=style,align="center")
t.hideturtle()

t.up()
t.goto(200,-50)
t.down()
t.color("gold")
style=("Gabriola",75,"bold")
t.write("Kareem",font=style,align="center")
t.hideturtle()

t.up()
t.goto(-380,-380)
t.down()
t.color("gray")
style=("Arial",20,"bold")
t.write("@ Ahmed_Ibrahem",font=style,align="center")
t.hideturtle()

#Drawing random dots

from random import randint
t.color("white")
t.speed(100)
for a in range(200): 
    t.begin_fill()
    t.circle(0.9)
    t.end_fill()
    t.penup()
    t.goto(randint(-500, 500), randint(-300, 270))
    t.pendown()