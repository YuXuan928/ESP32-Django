from machine import Pin,PWM
import time
GPIO = (5,4,0,2,14,12,13)
leds=[]
for i in GPIO:
    leds.append(Pin(i,Pin.OUT,value=0))
disp={'C':0,'D':1,'E':2,'F':3,'G':4,'A':5,'B':6}    
val=0
buzzer=PWM(Pin(15))
pitch={'C':262,'D':294,'E':330,'F':349,
       'G':392,'A':440,'B':493,'S':0}      
mario=(('E',100),('S',100),('E',100),('S',300),('E',100),('S',300),
        ('C',100),('S',100),('E',100),('S',300),('G',100),('S',700))
bee=(('G',100),('S',100),('E',100),('S',100),('E',100),('S',300),
     ('F',100),('S',100),('D',100),('S',100),('D',100),('S',300),
     ('C',100),('S',100),('D',100),('S',100),('E',100),('S',100),('F',100),('S',100),
     ('G',100),('S',100),('G',100),('S',100),('G',100),('S',300))
star=(('C',100),('S',100),('C',100),('S',100),('G',100),('S',100),('G',100),('S',100),
      ('A',100),('S',100),('A',100),('S',100),('G',100),('S',300),
      ('F',100),('S',100),('F',100),('S',100),('E',100),('S',100),('E',100),('S',100),
      ('D',100),('S',100),('D',100),('S',100),('C',100),('S',300))
sw=Pin(27,Pin.IN)
def callback(p):
    global val
    val=val+1
    if(val==4):
        val=0
    print(val)    
def music(count,melody):        
    for tone,beat in melody:
        if tone=='S':
            buzzer.duty(0)
            for i in range(7):
                leds[i].value(0)              
            time.sleep_ms(beat)
        else:
            if(count!=val):
                break
            buzzer.duty(512)
            buzzer.freq(pitch[tone])
            leds[disp[tone]].value(1)                      
            time.sleep_ms(beat)        
#sw.irq(trigger=Pin.IRQ_RISING, handler=callback)
sw.irq(trigger=Pin.IRQ_FALLING, handler=callback)            
while True:   
    if(val==1):
        music(val,mario)
    elif(val==2):
        music(val,bee)
    elif(val==3):
        music(val,star)
    else:
        buzzer.duty(0)