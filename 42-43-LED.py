from machine import Pin
import time
# print("Hello, ESP32!")

GPIO = (5,4,0,2)
leds = []
for i in GPIO:
    # print('i=',i)
    leds.append(Pin(i,Pin.OUT,value=0))
    # print('leds=',leds)

#        Pin(i,Pin.OUT,value=0)
# led5 = Pin(5, Pin.OUT, value=0)
# led4 = Pin(4, Pin.OUT, value=0)
# led0 = Pin(0, Pin.OUT, value=0)
# led2 = Pin(2, Pin.OUT, value=0)

#4-1
# while True:
#   led2.value(not led2.value())  #設定跟當前狀態相反
#   time.sleep_ms(1000)           #注意時間不可太短

#4-2
# while True:
#     # led5.value(not led5.value())
#     # print('led5 value=',led5.value())
#     # for i in range(4):
#     for i in range(3,-1,-1):
#         print('i=',i)
#         leds[i].value(1)
#         print(f'leds[{i}] = {leds[i]}')
#         time.sleep_ms(500)
#         leds[i].value(0)
#         time.sleep_ms(500)


#4-3 霹靂燈
# TABLE = ((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),  
#          (0,0,0,1),(0,0,1,0),(0,1,0,0),(1,0,0,0))

# 音量燈 4_3_2
TABLE = ((1,0,0,0),(1,1,0,0),(1,1,1,0),(1,1,1,1),
         (1,1,1,1),(1,1,1,0),(1,1,0,0),(1,0,0,0))

while True:
    for i in TABLE: #from 4-2修改以下
        for j in range(4):      #value(i), i=0是table第一個元素(1,0,0,0)
            leds[j].value(i[j]) #i[0]=1,i[1]=0,i[2]=0,i[3]=0, 
            print(f'j={j} : i[{j}]={i[j]}') #注意：value(i[j])是依序填(1,0,0,0,)
        time.sleep_ms(200)  
        print("------")
        
        #加閃爍，加下面三行，將4個led都關掉
        for j in range(4):  
            leds[j].value(0)
        time.sleep_ms(200)
        