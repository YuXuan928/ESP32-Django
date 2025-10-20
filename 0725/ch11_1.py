from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
import framebuf
i2c=I2C(1,freq=400000)
oled=SSD1306_I2C(128, 64, i2c)
asc=0x20
for y in range(6):
    for x in range(16):
       oled.text(chr(asc), x*8, y*8)
       asc=asc+1
oled.show()