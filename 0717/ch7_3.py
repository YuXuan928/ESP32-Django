from machine import Pin,PWM
import time
GPIO = (5,4,0,2,14,12,13)
sw=[]
for i in GPIO:
    sw.append(Pin(i,Pin.IN,Pin.PULL_UP))
    print(sw)
buzzer=PWM(Pin(15))
pitch={'C':523,
       'D':587,
       'E':659,
       'F':698,
       'G':784,
       'A':880,
       'B':988}
push={0:'C',
      1:'D',
      2:'E',
      3:'F',
      4:'G',
      5:'A',
      6:'B'}
while True:
    for i in range(7):
        if(sw[i].value()==0):
            buzzer.duty(512)
            buzzer.freq(pitch[push[i]])
            time.sleep_ms(100)
        else:
            buzzer.duty(0)