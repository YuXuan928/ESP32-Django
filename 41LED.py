from machine import Pin
import time
print("Hello, ESP32!")

led5 = Pin(5, Pin.OUT, value=0)

while True:
    led5.value(not led5.value())
    print(led5.value())

    time.sleep_ms(1000)