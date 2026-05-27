# Carbon Emission Tracking System

import random

print("🌍 Carbon Emission Tracker Started")

vehicle_km = random.randint(10, 100)
emission_factor = 0.21  # kg CO2 per km

carbon_emission = vehicle_km * emission_factor

print("🚗 Distance Travelled:", vehicle_km, "km")
print("💨 Estimated CO2 Emission:", round(carbon_emission, 2), "kg")

if carbon_emission > 15:
    print("⚠️ High Carbon Emission Detected")
else:
    print("✅ Carbon Emission Within Safe Range")
