# Renewable Energy Monitoring System

import random

print("⚡ Renewable Energy Monitor Started")

solar_power = random.randint(100, 1000)
wind_power = random.randint(100, 800)

total_energy = solar_power + wind_power

print("☀️ Solar Power:", solar_power, "W")
print("🌬 Wind Power:", wind_power, "W")
print("🔋 Total Energy Generated:", total_energy, "W")

if total_energy < 500:
    print("⚠️ Low Renewable Energy Generation")
else:
    print("✅ Energy Generation Stable")
