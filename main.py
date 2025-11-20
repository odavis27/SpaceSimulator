import pygame
import json
from camera import camera, MAXZOOM

pygame.init()

with open("planetaryStates.json", 'r') as f:
    json_string = f.read()
    f.close()
python_dict = json.loads(json_string)

# Print the resulting dictionary and its type
print(python_dict)
print(type(python_dict))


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

# Game loop
running = True
#psuedo_screen = pygame.surface((screen_width,screen_height))
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 4:  # Scroll up
                print("Scroll Up detected!")
                if Main_Cam.zoom < MAXZOOM: 
                    Main_Cam.zoom=Main_Cam.zoom*1.1
                # Implement your scroll up logic here
            elif event.button == 5:  # Scroll down
                print("Scroll Down detected!")
                if Main_Cam.zoom > 1: 
                    Main_Cam.zoom=Main_Cam.zoom*(1/1.1)
                # Implement your scroll down logic here
    # Clear the screen
    screen.fill(WHITE)

    # Draw All Planets
    # Define the rectangle for the ellipse
    # (x, y, width, height)
    ellipse_rect = (100, 150, 200, 100) 
    eve_rect = (0, 0, python_dict["eve"]["radius"],python_dict["eve"]["radius"]) 
    #eve_rect = (0, 0, 10000, 10000) 
    eve_rect = Main_Cam.scaleRect(eve_rect)
    # Draw a filled ellipse
    pygame.draw.ellipse(screen, RED, eve_rect)
    ellipse_rect = Main_Cam.scaleRect(ellipse_rect)
    # Draw a filled ellipse
    pygame.draw.ellipse(screen, RED, ellipse_rect)
    test = 6.02e4
    # Draw an ellipse with a border (thickness)
    # The last argument (5) specifies the line thickness
    ellipse_rect_bordered = (400, 200, 150, 250)
    pygame.draw.ellipse(screen, BLUE, ellipse_rect_bordered, 5)

    # Update the display
    pygame.display.flip()