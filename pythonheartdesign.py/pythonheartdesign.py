import math
from turtle import *

# screen setup
setup(700, 700)
bgcolor("Deepblue") # Background color for better contrast
title("Heart Design by Iqram")
speed(0)  # Fastest speed
tracer(2) # To speed up drawing (optional)
hideturtle()

def hearta(k):
    return 16 * math.sin(k)**3

def heartb(k):
    return 14 * math.cos(k) - 5 * \
           math.cos(2*k) - 2 * \
           math.cos(3*k) - \
           math.cos(4*k)

color("#F82C81")

# Start heart design
for i in range(550): #Even giving 5500 instead of 1000-6000 will produce a beautiful shape
    x = hearta(i) * 20
    y = heartb(i) * 20
    goto(x, y)
    pendown()
    goto(0, 0) # To draw a line from the center
penup()

done()