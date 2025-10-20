from machine import Pin,I2C,TouchPad
from ssd1306 import SSD1306_I2C
from font16x16 import *
import time
import random
i2c=I2C(1, freq=400000)
sw=TouchPad(Pin(27))
oled=SSD1306_I2C(128, 64, i2c)
str1='Number'
str2='01'
num=0

def drawText16x16(str,x,y,n):
    for i in range(n):
        x1=x
        y1=y
        a=font[ord(str[i])-0x30]
        for j in range(16):
            for k in range(2):                    
                b=a[j*2+k]
                for pixel in range(8):
                    if(b & 0x80 == 0x80):
                        oled.pixel(x1,y1,1)
                    else:
                        oled.pixel(x1,y1,0) 
                    b=b<<1                        
                    x1=x1+1
            x1=x
            y1=y1+1
        x=x+16     
def setPos(str,size):
    x=int((128-len(str)*size)/2)
    y=int((64-size)/2)
    return(x,y)
""""""
(x,y)=setPos(str1,8)
oled.text(str1,x,y-16)
(x,y)=setPos(str2,16)
n=len(str2)
drawText16x16(str2,x,y,n)
oled.show()
while True:  
    if(sw.read()<250):        
        time.sleep_ms(200)
        num=random.randrange(1,100)
        if(num<10):
            str2=str(0)+str(num)
        else:
            str2=str(num)       
        drawText16x16(str2,x,y,n)
        oled.show()
     
        