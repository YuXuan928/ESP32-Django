from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
import time
from font16x16 import *
i2c=I2C(scl=Pin(5), sda=Pin(4))
sw = Pin(0,Pin.IN,Pin.PULL_UP)
oled=SSD1306_I2C(128, 64, i2c)
str1='Timer'
str2='1234'
sec=0
csec=0
key=0
""""""
def int2str(t1,t2,t):
    if(t1<10):
        t=str(0)+str(t1)
    else:
        t=str(t1)
    if(t2<10):
        t=t+str(0)+str(t2)
    else:
        t=t+str(t2)
    return(t)     
def drawText16x16(x,y,n,str):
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
        oled.show()       
""""""       
x=int((128-len(str1)*8)/2)
y=10
oled.text(str1,x,y)
x=int((128-len(str2)*16)/2)
y=int((64-16)/2)
drawText16x16(x,y,4,str2)
while True:
    x=int((128-len(str2)*16)/2)
    y=int((64-16)/2)
    
    str2=int2str(sec,csec,str2)
    print(str2)
    drawText16x16(x,y,4,str2)
    
    if(sw.value()==1):        
        while(sw.value()==1):
            pass
        key=key+1
        if(key>2):
            key=0
        print(key)    
    if(key==0):
        sec=0
        csec=0
    elif(key==1):
        time.sleep_ms(1)
        csec=csec+1
        if(csec>99):
            csec=0
            sec=sec+1
            if(sec>59):
                sec=0
    elif(key==2):
        pass
     
        