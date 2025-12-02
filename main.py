import pygame
import json
from camera import camera, MAXZOOM
from constants import *
import caulculateOrbitPos as cop
from drawPlanets import drawPlanets
from constants import G
from planets import Eve


pygame.init()

with open("planetaryStates.json", 'r') as f:
    json_string = f.read()
    f.close()
planetaryInfo = json.loads(json_string)

# Print the resulting dictionary and its typeccc
print(planetaryInfo)
print(type(planetaryInfo))


# Set up the display
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Drawing an Ellipse")
#screen.gethe
#///////////////////////////////////
# MAIN VERY IMPORTANT THINGS:
Main_Cam = camera(screen)

# Define colors
RED = (255, 0, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
Main_Cam.zoom = 1000000
clock = pygame.time.Clock()
input_delay_counter = 0
ticks_between_inputs = 15
time_scale = 1
time = 0
flipper = True
# Game loop
running = True
#psuedo_screen = pygame.surface((screen_width,screen_height))
while running:
    input_delay_counter += 1
    clock.tick(60)  # Limit to 60 FPS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 4:  # Scroll up
                print("Scroll Up detected!")
                if Main_Cam.zoom < MAXZOOM: 
                    Main_Cam.zoom=round(Main_Cam.zoom*1.1)
                # Implement your scroll up logic here
            elif event.button == 5:  # Scroll down
                print("Scroll Down detected!")
                if Main_Cam.zoom > 1: 
                    Main_Cam.zoom=round(Main_Cam.zoom*(1/1.1))
                # Implement your scroll down logic here
    keys=pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        if input_delay_counter>=ticks_between_inputs:
            input_delay_counter=0
            time_scale = time_scale*5

    if keys[pygame.K_LEFT]:
        if input_delay_counter>=ticks_between_inputs and time_scale>1:
            input_delay_counter=0
            time_scale = time_scale*0.2
    screen.fill((255,255,255))

    Eve.update_position(time)
    drawPlanets(Main_Cam,planetaryInfo,time)                # its freezing in here!!!!


    focus = "eve"
    if focus == "kerbol": focus_pos = (0,0)
    else:
        focus_pos = cop.get_orbit_pos(planetaryInfo[focus]["apoapsis"],
                                planetaryInfo[focus]["eccentricity"],
                                sun_gravitational_parameter,time)
    Main_Cam.camPos = focus_pos
    #print(focus_pos)
    print(f"Zoom: {Main_Cam.zoom}")

    test = 6.02e4
    # Draw an ellipse with a border (thickness)
    # The last argument (5) specifies the line thickness
    ellipse_rect_bordered = (400, 200, 150, 250)
    #pygame.draw.ellipse(screen, BLUE, ellipse_rect_bordered, 5)

    if (time % 10) == 0:
        if flipper: flipper =False
        else: flipper = True
    if flipper:
        pass#pygame.draw.rect(screen,(0,255,255),(300,300,100,100))

    # Update the display
    pygame.display.flip()   
    time += (1*time_scale)
    #print(time, time_scale)