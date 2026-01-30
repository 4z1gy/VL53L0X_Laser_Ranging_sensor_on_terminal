import time
import board
import busio
import adafruit_vl53l0x

# הגדרת אפיק ה-I2C
i2c = busio.I2C(board.SCL, board.SDA)

# אתחול החיישן
vl53 = adafruit_vl53l0x.VL53L0X(i2c)

print("מתחיל מדידת מרחק...")

try:
    while True:
        # קריאת המרחק במילימטרים
        distance = vl53.range
        if (distance < 8190 | distance > 0):
            print(f"מרחק: {distance} מ''מ")
        time.sleep(0.5)
except KeyboardInterrupt:
    print("המדידה הופסקה.")
