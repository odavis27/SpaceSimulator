import pygame
import caulculateOrbitPos as cop
from constants import G
import numpy as np
from planets import Eve
from textures.textures import *


print(type(pygame.rect.Rect(0,0,0,0)))
def drawPlanets(camera,planetaryInfo,time):
    # draw the sun
    solar_gravitational_parameter = planetaryInfo["kerbol"]["mass"]*G  # m^3/s^2
    sun_rect = pygame.rect.Rect(0, 0, planetaryInfo["kerbol"]["radius"],planetaryInfo["kerbol"]["radius"]) 
    sun_rect = camera.scaleRect(sun_rect)
    sun_rect.center = (sun_rect.x,sun_rect.y)
    pygame.draw.ellipse(camera.screen, (255,200,0), sun_rect)

    #eve_pos = cop.get_orbit_pos(planetaryInfo["eve"]["apoapsis"],
    #                            planetaryInfo["eve"]["eccentricity"],
    #                            solar_gravitational_parameter,time)
    #//////////////////////////////////////////////////////////////////////////////
        # draw eve

    eve_rect = (Eve.position[0],Eve.position[1], Eve.radius, Eve.radius) 
    eve_rect = camera.scaleRect(eve_rect)
    pygame.draw.ellipse(camera.screen, (130,0,255), eve_rect)
    if abs(eve_rect[0]) < 2147483648 and abs(eve_rect[1]) < 2147483648:     # check if will cause big problems
        eve_image_rect.center = (eve_rect[0],eve_rect[1])
        camera.screen.blit(eve_image,eve_image_rect)