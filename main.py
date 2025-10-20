from machine import Pin,PWM
import time


# 4-4 單一LED
led=Pin(2,Pin.OUT)
pwm=PWM(led,freq=1000)  #說明freq (1000次/秒) 和 duty不同

#單一 led
while True:
    
    for i in range(0,1001,50):    #只到n-1，所以是1001
        pwm.duty(i)
        time.sleep_ms(100)

## 4-4-1 增加亮漸暗
    for i in range(1000,-1,-50):    #只到n-1，所以是1001
        pwm.duty(i)
        time.sleep_ms(100)









GPIO = (5,4,0,2)
leds = []
for i in GPIO:

    leds.append(Pin(i,Pin.OUT,value=0))






