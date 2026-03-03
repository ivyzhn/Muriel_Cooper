'''
Author: Ivy
Date: March 3rd, 2026
Purpose: Muriel Cooper
'''

from turtle import *

def drawRectangle(width, height):
    for i in range(2):
        forward(width)
        left(90)
        forward(height)
        left(90)

bgcolor("LemonChiffon1")
penup()
setpos(-20, -250)
pendown()
pencolor('black')
pensize(3)

begin_fill()
fillcolor('black')
drawRectangle(50,500)
end_fill()

penup()
setpos(-110, -250)
pendown()
pencolor('black')
pensize(3)

begin_fill()
fillcolor('black')
drawRectangle(50,500)
end_fill()

penup()
setpos(-200, -250)
pendown()
pencolor('black')
pensize(3)

begin_fill()
fillcolor('black')
drawRectangle(50,500)
end_fill()

penup()
setpos(-290, -250)
pendown()
pencolor('black')
pensize(3)

begin_fill()
fillcolor('black')
drawRectangle(50,500)
end_fill()

penup()
setpos(70, -250)
pendown()
pencolor('black')
pensize(3)

begin_fill()
fillcolor('black')
drawRectangle(50,650)
end_fill()

penup()
setpos(160, -400)
pendown()
pencolor('black')
pensize(3)

begin_fill()
fillcolor('black')
drawRectangle(50,650)
end_fill()


penup()
setpos(250, -250)
pendown()
pencolor('black')
pensize(3)

begin_fill()
fillcolor('black')
drawRectangle(50,500)
end_fill()


