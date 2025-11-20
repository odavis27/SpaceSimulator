import json
with open("planetaryStates.json", 'r') as f:
    json_string = f.read()
    f.close()
planetaryInfoE = json.loads(json_string)


G = 6.67430*10**-11  # gravitational constant in m^3 kg^-1 s^-2
sun_gravitational_parameter = planetaryInfoE["kerbol"]["mass"]*G  # m^3/s^2