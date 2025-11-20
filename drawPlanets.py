import pygame
import caulculateOrbitPos as cop
from constants import G
import numpy as np

eve_image = pygame.image.load("Eve.png")
eve_image_rect=eve_image.get_rect()


print(type(pygame.rect.Rect(0,0,0,0)))
def drawPlanets(camera,planetaryInfo,time):
    # draw the sun
    solar_gravitational_parameter = planetaryInfo["kerbol"]["mass"]*G  # m^3/s^2
    sun_rect = pygame.rect.Rect(0, 0, planetaryInfo["kerbol"]["radius"],planetaryInfo["kerbol"]["radius"]) 
    sun_rect = camera.scaleRect(sun_rect)
    sun_rect.center = (sun_rect.x,sun_rect.y)
    pygame.draw.ellipse(camera.screen, (255,200,0), sun_rect)

    eve_pos = cop.get_orbit_pos(planetaryInfo["eve"]["apoapsis"],
                                planetaryInfo["eve"]["eccentricity"],
                                solar_gravitational_parameter,time)
    # draw eve
    eve_rect = (eve_pos[0],eve_pos[1], planetaryInfo["eve"]["radius"],planetaryInfo["eve"]["radius"]) 
    eve_rect = camera.scaleRect(eve_rect)
    pygame.draw.ellipse(camera.screen, (130,0,255), eve_rect)
    if abs(eve_rect[0]) < 2147483648 and abs(eve_rect[1]) < 2147483648:
        eve_image_rect.center = (eve_rect[0],eve_rect[1])
        camera.screen.blit(eve_image,eve_image_rect)
    cx = camera.screen.get_width() // 2
    cy = camera.screen.get_height() // 2

    e = planetaryInfo["eve"]["eccentricity"]
    a = planetaryInfo["eve"]["apoapsis"] / (1 + e)
    c = a * e
    b = np.sqrt(a*a - c*c)

    # ellipse center (shifted so that the left focus sits at (cx, cy))
    ellipse_center_x = cx + c
    ellipse_center_y = cy

    # bounding box
    rect = pygame.Rect(
        ellipse_center_x - a,
        ellipse_center_y - b,
        2*a,
        2*b
    )
    print(rect)
    print(a,b)
    rect = camera.scaleRect(rect)
    if abs(rect.x) < camera.screen.get_width() and abs(rect.y) < camera.screen.get_height():

        print("functioning")
        print(rect)
        pygame.draw.ellipse(camera.screen, (0,0,0), rect, 9)
    pygame.draw.ellipse(camera.screen, (0,0,0), rect, 9)
