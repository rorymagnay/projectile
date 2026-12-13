# generate_data.py
# Runs the simulator with many random launches to build a training dataset

import numpy as np
import pandas as pd
from simulate import simulate

N_SAMPLES = 5000
rng = np.random.default_rng(seed=42)       # fixed seed = identical data every run

speeds = rng.uniform(5, 40, N_SAMPLES)     # launch speeds, m/s
angles = rng.uniform(10, 80, N_SAMPLES)    # launch angles, degrees

ranges = []
for i, (s, a) in enumerate(zip(speeds, angles)):
    ranges.append(simulate(s, a))
    if (i + 1) % 1000 == 0:
        print(f"{i + 1}/{N_SAMPLES} done")

df = pd.DataFrame({"speed": speeds, "angle": angles, "range": ranges})
df.to_csv("data.csv", index=False)
print(f"Saved {len(df)} rows to data.csv")
print(df.describe())