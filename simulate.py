# simulate.py
# Simulates a projectile with optional quadratic air resistance

import math

def simulate(speed, angle_deg, drag=True, mass=0.057, diameter=0.067,
             drag_coeff=0.55, dt=0.001):
    # Defaults model a tennis ball
    g = 9.81                              # gravity, m/s^2
    rho = 1.225                           # air density at sea level, kg/m^3
    area = math.pi * (diameter / 2)**2    # cross-sectional area, m^2
    k = 0.5 * rho * drag_coeff * area / mass if drag else 0.0

    angle = math.radians(angle_deg)
    x, y = 0.0, 0.0
    vx = speed * math.cos(angle)
    vy = speed * math.sin(angle)

    while y >= 0:
        v = math.sqrt(vx**2 + vy**2)      # current speed
        ax = -k * v * vx                  # drag opposes horizontal motion
        ay = -g - k * v * vy              # gravity plus drag, vertically
        x += vx * dt
        y += vy * dt
        vx += ax * dt
        vy += ay * dt
    return x

if __name__ == "__main__":
    speed, angle = 20, 45
    exact = speed**2 * math.sin(2 * math.radians(angle)) / 9.81
    print(f"No drag (simulated): {simulate(speed, angle, drag=False):.2f} m")
    print(f"No drag (exact):     {exact:.2f} m")
    print(f"With drag:           {simulate(speed, angle):.2f} m")