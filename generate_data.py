
import pandas as pd
import numpy as np

np.random.seed(42)

buildings = {
    "ENG01": "Engineering Block",
    "LAB02": "Computer Lab",
    "LIB03": "University Library",
    "HOS04": "Boys Hostel",
    "HOS05": "Girls Hostel",
    "ADM06": "Administration Block"
}

rows = []

dates = pd.date_range(
    start="2026-01-01",
    periods=500,
    freq="h"
)

for i in range(500):
    building_id = np.random.choice(list(buildings.keys()))
    building_name = buildings[building_id]

    hour = dates[i].hour

    if 8 <= hour <= 17:
        occupancy = np.random.randint(20, 150)
    else:
        occupancy = np.random.randint(0, 20)

    energy = np.random.uniform(10, 100)

    if occupancy == 0:
        energy = np.random.uniform(5, 30)

    meter_id = "MTR" + str(np.random.randint(1000, 9999))

    rows.append([
        dates[i],
        building_id,
        building_name,
        meter_id,
        round(energy, 2),
        occupancy,
        "Yes" if occupancy > 0 else "No"
    ])

df = pd.DataFrame(rows, columns=[
    "timestamp",
    "building_id",
    "building_name",
    "meter_id",
    "energy_kwh",
    "occupancy_count",
    "occupied"
])

df.loc[5, "energy_kwh"] = np.nan
df.loc[15, "building_id"] = "BAD-ID"
df.loc[25, "meter_id"] = "WRONG"
df.loc[35, "energy_kwh"] = 9999
df.loc[45, "occupancy_count"] = np.nan
df.loc[55, "timestamp"] = df.loc[54, "timestamp"]
df.loc[65, "building_name"] = None
df.loc[75, "meter_id"] = "123ABC"

df.to_csv("campus_energy.csv", index=False)

print("Dataset created successfully!")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))
print(df.head(10))
