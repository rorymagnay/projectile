# simulate.py
# Simulates a projectile launched at a given speed and angle (no air resistance yet)

import math

def simulate(speed, angle_deg, dt=0.001):
    g = 9.81                       # gravity, m/s^2
    angle = math.radians(angle_deg)
    x, y = 0.0, 0.0                # start at the origin
    vx = speed * math.cos(angle)   # horizontal velocity
    vy = speed * math.sin(angle)   # vertical velocity

    while y >= 0:                  # step forward until it hits the ground
        x += vx * dt               # move a tiny bit horizontally
        y += vy * dt               # move a tiny bit vertically
        vy -= g * dt               # gravity reduces vertical velocity
    return x                       # horizontal distance travelled

if __name__ == "__main__":
    speed, angle = 20, 45
    simulated = simulate(speed, angle)
    exact = speed**2 * math.sin(2 * math.radians(angle)) / 9.81
    print(f"Simulated: {simulated:.2f} m")
    print(f"Exact formula: {exact:.2f} m")