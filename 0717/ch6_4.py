from machine import Pin
import time
import tm1637
tm=tm1637.TM1637(clk=Pin(25), dio=Pin(26))
tm.brightness(1)
while True:    
    tm.write([0x06, 0x5B|0x80, 0x4F, 0x66])
    time.sleep(1)
    tm.show('HELP')
    time.sleep(1)