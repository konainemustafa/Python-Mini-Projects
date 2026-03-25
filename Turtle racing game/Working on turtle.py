from turtle import Turtle , Screen
jon=Turtle()
jon.shape("turtle")
screen = Screen()
def move_backward():
    jon.backward(30)
def move_forward():
    jon.forward(30)
def move_right():
    jon.right(20)
def move_left():
    jon.speed("fast")
    jon.left(20)
def clear_screen():
    jon.clear()
    jon.speed("fastest")
    jon.hideturtle()
    jon.penup()
    jon.goto(0,0)
    jon.setheading(0)
    jon.pendown()
    jon.showturtle()
screen.listen()
screen.onkey(key="w" , fun = move_forward)
screen.onkey(key="s" , fun = move_backward)
screen.onkey(key="d" , fun = move_right)
screen.onkey(key="a" , fun = move_left)
screen.onkey(key="c" , fun = clear_screen)
screen.exitonclick()