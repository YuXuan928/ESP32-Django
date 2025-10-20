from machine import Pin,PWM
import time
buzzer=PWM(Pin(15))
pitch={'C':523,
       'D':587,
       'E':659,
       'F':698,
       'G':784,
       'A':880,
       'B':988,
       'S':0}
melody=(('E',100),('S',100),('E',100),('S',300),('E',100),('S',300),
        ('C',100),('S',100),('E',100),('S',300),('G',100),('S',700))
for tone,beat in melody:
    if tone=='S':
        buzzer.duty(0)
        time.sleep_ms(beat)
    else:
        buzzer.duty(512)
        buzzer.freq(pitch[tone])
        time.sleep_ms(beat)