import numpy as np

def orbit_position_2D(r_a, e, mu, t, tol=1e-10, max_iter=100):
    """
    Compute the (x, y) position in a 2D elliptical orbit.

    Parameters
    ----------
    r_a : float
        Apoapsis distance (maximum radius).
    e : float
        Orbital eccentricity (0 <= e < 1).
    mu : float
        Gravitational parameter (G*M).
    t : float
        Time since periapsis passage.
    tol : float
        Convergence tolerance for solving Kepler’s equation.
    max_iter : int
        Maximum number of iterations for solving Kepler’s equation.

    Returns
    -------
    x, y : floats
        Cartesian coordinates in the orbital plane.
    """

    # Step 1: Semi-major axis
    a = r_a / (1 + e)

    # Step 2: Mean motion
    n = np.sqrt(mu / a**3)

    # Step 3: Mean anomaly
    M = n * t

    # Step 4: Solve Kepler’s equation for eccentric anomaly E
    E = M  # initial guess
    for _ in range(max_iter):
        f = E - e * np.sin(E) - M
        f_prime = 1 - e * np.cos(E)
        delta_E = -f / f_prime
        E += delta_E
        if abs(delta_E) < tol:
            break

    # Step 5: Radius and true anomaly
    r = a * (1 - e * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2),
                        np.sqrt(1 - e) * np.cos(E / 2))

    # Step 6: Cartesian coordinates
    x = r * np.cos(nu)
    y = r * np.sin(nu)

    return x, y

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