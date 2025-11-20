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
        
{
    "moho": {
        "mass": 2.5263314e21,
        "radius": 250000,
        "SOI": 9646663,
        "apoapsis": 6315764980.5,
        "periapsis": 4210510627.5
    },
    "eve": {
        "mass": 1.2243980e23,
        "radius": 700000,
        "SOI": 85109365,
        "apoapsis": 9931011387.2,
        "periapsis": 9734357700.8
    }
}
