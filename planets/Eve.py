import loadPlanets
import caulculateOrbitPos as cop
from constants import *

global mass, radius, SOI, apoapsis, periapsis, eccentricity, position, pos

mass = planetaryInfo["eve"]["mass"]
radius = planetaryInfo["eve"]["radius"]
SOI = planetaryInfo["eve"]["SOI"]
apoapsis = planetaryInfo["eve"]["apoapsis"]
periapsis = planetaryInfo["eve"]["periapsis"]
eccentricity = planetaryInfo["eve"]["eccentricity"]

position = cop.get_orbit_pos(planetaryInfo["eve"]["apoapsis"],
                            planetaryInfo["eve"]["eccentricity"],
                            solar_gravitational_parameter,0)
pos = position

# Changable Parameters

def update_position(time):
    global pos, position
    position = cop.get_orbit_pos(planetaryInfo["eve"]["apoapsis"],
                            planetaryInfo["eve"]["eccentricity"],
                            solar_gravitational_parameter,time)
    pos = position
    
#eve_rect = (eve_pos[0],eve_pos[1], planetaryInfo["eve"]["radius"],planetaryInfo["eve"]["radius"]) 
#eve_rect = camera.scaleRect(eve_rect)