import turtle

#--setup

wn = turtle.Screen()
wn.bgcolor("lightgreen")

tess = turtle.Turtle()

#-function

def drawpoly(someturtle, someside, somesize):
    angle = 360 / someside
    for i in range(someside):
        someturtle.forward(somesize)
        someturtle.left(angle)

def drawSpiral(someturtle, angle):
    size = 1
    for i in range(100):
        someturtle.forward(size)
        someturtle.right(angle)
        size = size + 2
#-exercise
    # tess.color("hotpink")
    # drawpoly(tess, 8, 50)
#-exercise 3
# tess.pencolor("blue")
# tess.penup()
# tess.goto(-150,0)
# tess.pendown()
# drawSpiral(tess, 90)
#
# tess.penup()
# tess.goto(-150,0)
# tess.pendown()
# drawSpiral(tess, 89)



def drawEquitrtiangle(someturtle, somesize):
    drawpoly(someturtle, 3, somesize)

def drawStar(someturtle, somesize):
        for i in range(5):
            someturtle.forward(somesize)
            someturtle.right(144)

def drawSprite(someturtle, legs, length):
    angle = 360 / legs
    for i in range(legs):
        someturtle.forward(length)
        someturtle.backward(length)
        someturtle.left(angle)

#-exercise4


# drawEquitrtiangle(tess, 100)

#-exercise5

# tess.color("hotpink")
# tess.penup()
# tess.goto(-150, 0)
# tess.pendown()
#
# for i in range(5):
#     drawStar(tess, 100)
#     tess.penup()
#     tess.forward(350)
#     tess.right(144)
#     tess.pendown()

#-exercise6

drawSprite(tess, 15, 120)



#-fihish

wn.exitonclick()