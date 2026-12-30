import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Demand Side Management Model

print("DEMAND SIDE MANAGEMENT MODEL")
print("Smart Scheduling of High-Consumption Appliances")

# Appliance details
appliances = {
    "AC": 2.0,
    "Water Heater": 2.5,
    "Washing Machine": 1.0,
    "EV Charger": 3.0
}

# Electricity tariff
peak_rate = 8
off_peak_rate = 4

# Scheduling appliances
schedule = {
    "AC": "Peak Hours",
    "Water Heater": "Off-Peak Hours",
    "Washing Machine": "Off-Peak Hours",
    "EV Charger": "Off-Peak Hours"
}

print("\nAppliance Scheduling Results")

for appliance, power in appliances.items():
    time = schedule[appliance]

    if time == "Peak Hours":
        cost = power * peak_rate
    else:
        cost = power * off_peak_rate

    print(appliance, "-", time, "- Cost:", cost)

# Graph
labels = list(appliances.keys())
values = list(appliances.values())

plt.bar(labels, values)
plt.xlabel("Appliances")
plt.ylabel("Power Consumption (kW)")
plt.title("Smart Appliance Scheduling")
plt.show()