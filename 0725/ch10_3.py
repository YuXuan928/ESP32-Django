from machine import Pin,I2C
from lcd_api import LcdApi
from i2c_lcd import I2cLcd
import time
I2C_ADDR = 0x27
Rows = 2
Columns = 16
msg = "Count"
n = 0
i2c = I2C(1, freq=400000)     
lcd = I2cLcd(i2c, I2C_ADDR, Rows, Columns)   
lcd.clear()
lcd.putstr(msg)
while True:
    lcd.move_to(0,1)
    lcd.putchar(chr(n+0x30))
    n = n + 1
    if(n > 9):
        n = 0
    time.sleep(1)    

      



       
   