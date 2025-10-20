from machine import Pin,I2C
from ssd1306 import SSD1306_I2C
from bitmap import *
i2c=I2C(1,freq=400000)
oled=SSD1306_I2C(128, 64, i2c)
def drawBitmap(x,y,w,h,p):
    x1=x
    y1=y
    w=w//8
    for i in range(h):
        for j in range(w):                    
            b=p[i*w+j]
            for pixel in range(8):
                if(b & 0x80 == 0x80):
                    oled.pixel(x1,y1,1)
                else:
                    oled.pixel(x1,y1,0) 
                b=b<<1                        
                x1=x1+1
        x1=x
        y1=y1+1    
""""""
x=32
y=0
drawBitmap(x,y,64,64,mickey1)
oled.show()
     
        