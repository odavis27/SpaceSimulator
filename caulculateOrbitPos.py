import pygame
import numpy as np
import sys
import time


# -------------------------
# Orbit math
# -------------------------
def get_orbit_pos(a, e, mu, t):
    n = np.sqrt(mu / a**3)   # mean motion
    M = n * t

    # solve Kepler equation with Newton method
    E = M
    for _ in range(20):
        E -= (E - e*np.sin(E) - M) / (1 - e*np.cos(E))

    # true anomaly
    nu = 2 * np.arctan2(
        np.sqrt(1 + e) * np.sin(E/2),
        np.sqrt(1 - e) * np.cos(E/2)
    )

    r = a * (1 - e*np.cos(E))
    x = r * np.cos(nu)
    y = r * np.sin(nu)
    return x, y

if __name__ == "__main__":

    # -------------------------
    # Pygame setup
    # -------------------------
    pygame.init()
    WIDTH, HEIGHT = 800, 800
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    # Orbit parameters
    e = 0.6
    r_a = 300
    a = r_a / (1 + e)
    mu = 1.0

    cx, cy = WIDTH // 2, HEIGHT // 2

    # Time variable
    t = 0.0
    orbit_speed = 1000.0   # adjust this to speed up / slow down orbit

    # Precompute orbit shape
    orbit_pts = []
    for i in range(400):
        E = 2 * np.pi * i / 400
        r = a * (1 - e * np.cos(E))
        nu = 2 * np.arctan2(
            np.sqrt(1+e)*np.sin(E/2),
            np.sqrt(1-e)*np.cos(E/2)
        )
        x = r*np.cos(nu)
        y = r*np.sin(nu)
        orbit_pts.append((cx + x, cy + y))


    # -------------------------
    # Main loop
    # -------------------------
    previous_time = time.time()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((0, 0, 0))

        # draw orbit path
        for p in orbit_pts:
            pygame.draw.circle(screen, (120, 120, 255), (int(p[0]), int(p[1])), 1)

        # draw planet
        pygame.draw.circle(screen, (255, 255, 0), (cx, cy), 10)

        # time delta (THIS FIXES THE NON-MOVING ORBIT)
        now = time.time()
        dt = now - previous_time
        previous_time = now

        t += dt * orbit_speed   # use real elapsed time

        # compute satellite position
        x, y = get_orbit_pos(a, e, mu, t)
        px, py = int(cx + x), int(cy + y)

        pygame.draw.circle(screen, (255, 50, 50), (px, py), 8)
        print(x, y)
        pygame.display.flip()
        clock.tick(60)