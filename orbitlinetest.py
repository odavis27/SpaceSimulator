import pygame
import math

# ------------------------------
# PARAMETERS
# ------------------------------
r_a = 300         # apoapsis distance (farthest point)
r_p = 100         # periapsis distance (closest point)
e = (r_a - r_p) / (r_a + r_p)  # eccentricity, just to double-check
planet_x, planet_y = 400, 300   # screen position of the planet (focus)
orbital_speed = 0.01  # angular speed for animation

# Compute ellipse geometry
a = (r_a + r_p) / 2           # semi-major axis
c = a * e                      # distance from center to focus
b = math.sqrt(a**2 - c**2)    # semi-minor axis

# Ellipse center
ellipse_center_x = planet_x + c
ellipse_center_y = planet_y

# ------------------------------
# PYGAME SETUP
# ------------------------------
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
running = True

# Angle of satellite around ellipse
theta = 0

# ------------------------------
# MAIN LOOP
# ------------------------------
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))  # black background

    # Draw ellipse
    rect = pygame.Rect(
        ellipse_center_x - a,
        ellipse_center_y - b,
        2 * a,
        2 * b
    )
    pygame.draw.ellipse(screen, (255, 255, 255), rect, 2)

    # Draw planet at focus
    pygame.draw.circle(screen, (0, 255, 0), (int(planet_x), int(planet_y)), 8)

    # --------------------------
    # Draw satellite
    # Parametric ellipse equations (shifted by focus)
    sat_x = ellipse_center_x + a * math.cos(theta) - c
    sat_y = ellipse_center_y + b * math.sin(theta)
    pygame.draw.circle(screen, (255, 0, 0), (int(sat_x), int(sat_y)), 5)

    # Increment angle
    theta += orbital_speed
    if theta > 2 * math.pi:
        theta -= 2 * math.pi

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
