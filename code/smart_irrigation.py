# Smart Irrigation Simulation

import random

print("🌱 Smart Irrigation System Started")

soil_moisture = random.randint(10, 100)
temperature = random.randint(20, 45)

print("Soil Moisture:", soil_moisture, "%")
print("Temperature:", temperature, "°C")

if soil_moisture < 40 and temperature > 30:
    print("💧 Irrigation ON")
else:
    print("✅ Irrigation OFF")
