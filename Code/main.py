import network
import urequests
import socket
import time
from machine import Pin

API_KEY = "5SBBVOEFRU7V04IH"
SENSOR1 = Pin(17, Pin.IN, Pin.PULL_UP)
SENSOR2 = Pin(27, Pin.IN, Pin.PULL_UP)
DISTANCE_CM = 20.0

wlan = network.WLAN(network.STA_IF)
wlan.active(False)
time.sleep(0.5)
wlan.active(True)
wlan.connect("Wokwi-GUEST", "")

print("Connecting to WiFi", end="")
timeout = 0
while not wlan.isconnected() and timeout < 20:
    print(".", end="")
    time.sleep(0.5)
    timeout += 1

if wlan.isconnected():
    print("\nWiFi Connected! IP:", wlan.ifconfig()[0])
else:
    print("\nWiFi timeout")

def send_to_thingspeak(speed_kmh):
    if not wlan.isconnected():
        print("Skipping ThingSpeak (no WiFi)")
        return
    try:
        # Resolve ThingSpeak IP first to prevent OSError: -2
        addr = socket.getaddrinfo("api.thingspeak.com", 443)[0][-1][0]
        url = f"https://{addr}/update?api_key={API_KEY}&field1={round(speed_kmh, 2)}"
        headers = {"Host": "api.thingspeak.com"}
        r = urequests.get(url, headers=headers)
        print(f"ThingSpeak response: {r.status_code}")
        r.close()
    except Exception as e:
        print("ThingSpeak network note:", e)

print("Speed monitor armed. Click Sensor 1 then Sensor 2...")

while True:
    if SENSOR1.value() == 0:
        t1 = time.ticks_ms()
        print("Sensor 1 triggered")

        while SENSOR2.value() != 0:
            time.sleep_ms(1)

        t2 = time.ticks_ms()
        elapsed = time.ticks_diff(t2, t1) / 1000.0
        if elapsed > 0:
            speed_ms = (DISTANCE_CM / 100.0) / elapsed
            speed_kmh = speed_ms * 3.6
            print(f"Speed: {speed_kmh:.2f} km/h")
            send_to_thingspeak(speed_kmh)

        time.sleep(1)