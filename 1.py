from openrgb import OpenRGBClient
from openrgb.utils import RGBColor
import time

# OpenRGB 서버 연결
client = OpenRGBClient()

# 모든 RGB 장치 가져오기
devices = client.devices
print("Detected devices:", [d.name for d in devices])

# LED 상태 실시간 읽기
try:
    while True:
        for dev in devices:
            print(f"\nDevice: {dev.name}")
            for i, led in enumerate(dev.leds):
                print(f" LED {i}: {led.name} - RGB {led.color}")
        time.sleep(1)  # 1초마다 갱신
except KeyboardInterrupt:
    print("Stopped.")
