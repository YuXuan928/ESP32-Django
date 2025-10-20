from machine import Pin,PWM,TouchPad
from neopixel import NeoPixel
import time
import random
touch = TouchPad(Pin(27))
sp = PWM(Pin(0,Pin.OUT))
np = NeoPixel(Pin(2),16)
sp.duty(0)
white = (255,255,255)
dark = (0,0,0)
pixel = 0
start = 0
while True:   
    if(touch.read()<=250):
        time.sleep(1)
        for i in range(16):
            np[i]=dark
        np.write()       
        n=random.randrange(100)
        for i in range(start,n+1):
            pixel=i%16
            np[pixel]=white
            np.write()
            sp.duty(500)
            sp.freq(1000)
            time.sleep_ms(20)
            sp.duty(0)
            np[pixel]=dark
            np.write()
            time.sleep_ms(10)
            if(i==n):
                np[pixel]=white
                np.write()
                sp.duty(0)
                start=pixel