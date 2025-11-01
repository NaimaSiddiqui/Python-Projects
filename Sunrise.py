import random 
import turtle 
 
number_of_steps = 500 
number_of_stars = 200 
sun_size = 50 
width = 400 
height = 200 
sun_movement_steps=0
from collections import namedtuple 
RangeLimits = namedtuple("RangeLimits", "start, end") 
Colour = namedtuple("Colour", "red, green, blue") 
sky_colour = RangeLimits( 
    Colour(0 / 255, 0 / 255, 0 / 255), 
    Colour(0 / 255, 191 / 255, 255 / 255), 
) 
 
star_colour = RangeLimits( 
    Colour(1, 1, 1), 
    sky_colour.end, 
) 
sun_colour = RangeLimits( 
    Colour(10 / 255, 10 / 255, 10 / 255), 
    Colour(249 / 255, 215 / 255, 28 / 255)
) 
sun_x_coordinate = 0 
sun_y_position = RangeLimits( 
    -height / 2 - sun_size / 2, 
 

    height / 2 - height / 8, 
) 
def calculate_colour_change(start: Colour,end: Colour,n_steps: int,): 
    red_step = (end.red - start.red) / n_steps 
    green_step = (end.green - start.green) / n_steps 
    blue_step = (end.blue - start.blue) / n_steps 
    return Colour(red_step, green_step, blue_step) 

# Set up the window for the animation 
# Sky 
sky = turtle.Screen() 
sky.setup(width, height) 
sky.tracer(0) 
sky.title("Good morning...") 
sky.bgcolor(sky_colour.start) 
 


#### 
# Calculate step sizes needed for colour changes 
sky_colour_steps = calculate_colour_change( 
    sky_colour.start, sky_colour.end, number_of_steps 
) 
 
#### 
# Start animation 
current_sky_colour = sky_colour.start._asdict() 
current_star_colour = star_colour.start._asdict() 
current_sun_colour = sun_colour.start._asdict() 
current_sun_y_position = sun_y_position.start 
for _ in range(number_of_steps): 
    # Sky 
    current_sky_colour["red"] += sky_colour_steps.red 
    current_sky_colour["green"] += sky_colour_steps.green 
    current_sky_colour["blue"] += sky_colour_steps.blue 
    # Change the background to use the new colour 
    sky.bgcolor(current_sky_colour.values()) 
    
    sky.update() 
turtle.done() 
 

