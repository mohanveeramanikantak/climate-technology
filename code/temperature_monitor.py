# Temperature Monitoring System

import random

temperature = random.randint(20, 45)

print("🌡 Current Temperature:", temperature, "°C")

if temperature > 35:
    print("⚠️ Extreme Heat Warning")

elif temperature > 30:
    print("⚠️ High Temperature Alert")

else:
    print("✅ Temperature Normal")
