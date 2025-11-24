import turtle

turtle.setup(400,500)                # Determine the window size
wn = turtle.Screen()                 # Get a reference to the window
wn.title("Handling keypresses!")     # Change the window title
wn.bgcolor("turquoise")             # Set the background color
mazerunner = turtle.Turtle()   
mazerunner.shape("turtle")
mazemaker = turtle.Turtle() 
mazerunner.penup()
import random           # Create our favorite turtle
mazemaker.pensize(3)
mazemaker.speed (0)
length = 35
width = 35
wall_drawn = 0
font_setup = ("Courier", 20, "bold")
timer = 60
counter_interval = 1000   #1000 represents 1 second
timer_up = False
counter =  turtle.Turtle()
counter.hideturtle()
counter.penup()
counter.goto(-350,350)

def countdown():
  global timer, timer_up
  counter.clear()
  if timer <= 0:
    counter.write("Time's Up", font=font_setup)
    timer_up = True
  else:
    counter.write("Timer: " + str(timer), font=font_setup)
    timer -= 1
    counter.getscreen().ontimer(countdown, counter_interval) 

for i in range (20):
   random_length = random.randint(10, length-5)
   mazemaker.forward(random_length)
   mazemaker.penup()
   mazemaker.forward(40)
   mazemaker.pendown()
   distance_left = length-random_length
   mazemaker.forward(distance_left)
   mazemaker.left(90)
   mazemaker.forward(length)
   mazemaker.left(90)
   length += width

door= 50
wall_start = random.randint (1, (length -10))

mazemaker.forward(wall_start)
mazemaker.penup()
mazemaker.left(90)
mazemaker.pendown()
mazemaker.forward(30)
mazemaker.left(180)
mazemaker.forward(30)
mazemaker.left(90)
mazemaker.penup()
mazemaker.forward(door+20)
mazemaker.pendown()
mazemaker.forward(length-(wall_start))

# The next four functions are our "event handlers".
def forward():
   mazerunner.forward(15)

def left():
   mazerunner.left(30)

def right():
   mazerunner.right(30)

def h4():
    wn.bye()                        # Close down the turtle window

# These lines "wire up" keypresses to the handlers we've defined.
wn.onkey(forward, "w")
wn.onkey(left, "a")
wn.onkey(right, "d")
wn.onkey(h4, "s")

# Now we need to tell the window to start listening for events,
# If any of the keys that we're monitoring is pressed, its
# handler will be called.
wn.ontimer(countdown, counter_interval) 
wn.listen()
wn.mainloop()