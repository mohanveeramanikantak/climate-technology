# Pollution Monitoring System

import random

air_quality = random.randint(50, 300)

print("🌫 Air Quality Index:", air_quality)

if air_quality > 200:
    print("🚨 Hazardous Pollution Level")

elif air_quality > 100:
    print("⚠️ Moderate Pollution")

else:
    print("✅ Air Quality Good")
