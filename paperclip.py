import turtle

screen = turtle.Screen()
screen.title("Spinning Paperclip")
screen.bgcolor("white")

paperclip = turtle.Turtle()
paperclip.speed(0)
paperclip.pensize(5)
paperclip.color("silver")

def draw_paperclip():
    paperclip.clear()
    paperclip.penup()
    paperclip.goto(0, 0)
    paperclip.pendown()
    
    # Draw paperclip shape
    paperclip.circle(50, 270)
    paperclip.circle(100, 90)
    paperclip.circle(100, -90)
    paperclip.circle(50, 270)
    
    # Inner part
    paperclip.right(90)
    paperclip.forward(50)
    paperclip.left(90)
    paperclip.forward(15)
    paperclip.circle(15, 180)
    paperclip.forward(15)

def rotate():
    paperclip.right(5)
    draw_paperclip()
    screen.ontimer(rotate, 50)

rotate()
screen.mainloop()

