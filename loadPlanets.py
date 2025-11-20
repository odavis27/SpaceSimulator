import pygame
import json
with open("planetaryStates.json", 'r') as f:
    json_string = f.read()
    f.close()
python_dict = json.loads(json_string)

class planet:
    def __init__(self,mass,radius,SOI,apoapsis,periapsis):
        # Initial Creation Paramaters
        self.mass = mass
        self.radius = radius
        self.SOI = SOI
        self.apoapsis = apoapsis
        self.periapsis = periapsis
        # Changable Parameters
        self.position = (0,0)
    def update_position(time):
        time

def load_planets():
    with open("planetaryStates.json", 'r') as f:
        json_string = f.read()
        f.close()
    python_dict = json.loads(json_string)
    return python_dict