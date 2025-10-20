from machine import Pin,I2C
from lcd_api import LcdApi
from i2c_lcd import I2cLcd
import time
I2C_ADDR = 0x27
Rows = 2
Columns = 16
msg1 = "1234567890"
msg2 = "Python"
buf = []
i2c = I2C(1, freq=400000)     
lcd = I2cLcd(i2c, I2C_ADDR, Rows, Columns)
def mov2buf():
    n=len(msg2)
    for i in range(n):
        a=list(msg2[i])
        buf.extend(a)
    for i in range(n,16,1):
        buf.append(chr(32))  
def shiftLeft():
    temp=buf[0]
    for i in range(15):
        buf[i]=buf[i+1]
    buf[15]=temp    
mov2buf()
lcd.clear()
xPos=int((Columns-len(msg1))/2)
lcd.move_to(xPos,0)
lcd.putstr(msg1)
while True:
    lcd.move_to(0,1)
    for i in range(16):
        lcd.putchar(buf[i])
    shiftLeft()
    time.sleep(0.1)




       
   