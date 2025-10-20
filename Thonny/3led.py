from machine import Pin
import time

GPIO = (25,26,27) # RGB
leds=[]

for i in GPIO:
    leds.append(Pin(i,Pin.OUT,value=1))

# while True:
#     for i in range(3):
#         leds[i].value(0)       #output low才是點亮LED
#         time.sleep_ms(500)
#         leds[i].value(1)

# 4_5_1 混色

TABLE = ((0,1,1),(1,0,1),(1,1,0),(0,0,1), #0才是點亮
         (1,0,0),(0,1,0),(0,0,0))  #紅綠藍黃青洋紅白

# while True:
#     for j in TABLE:   # j=(0,1,1)紅 -> (1,0,1)綠
#         for i in range(3):
#             leds[i].value(j[i]) #加混色
#             print(f'i={i} : j[{i}]={j[i]}')
#         print("------")
#         time.sleep_ms(500) #加混色



#4-5-2 3色呼吸燈

from machine import PWM
pwm=[]
for i in leds:    
    pwm.append(PWM(i,1000,duty=1023)) #設high燈才不會亮

while True:
    for i in range(3):
        
  #rgb呼吸燈 4_5_2 start
        for j in range(1000,-1,-50): #先大->小才是由暗->亮
            pwm[i].duty(j)
            time.sleep_ms(50)
        for j in range(0,1001,50): #
            pwm[i].duty(j)
            time.sleep_ms(50)
  #rgb呼吸燈 4_5_2 end