import turtle

# creating canvas
turtle.Screen().bgcolor("Blue")

sc = turtle.Screen()
sc.setup(500, 500)

turtle.title("Welcome to Turtle Window")

#turtle object creation
board = turtle.Turtle()

# creating a square
for i in range(4):
    board.forward(200)
    board.left(90)
    i = i+1

turtle.done()



