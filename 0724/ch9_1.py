from machine import Pin,SPI
cs=Pin(15,Pin.OUT)
spi=SPI(1,10000000)
DECODEMODE=const(9)
INTENSITY=const(10)
SCANLIMIT=const(11)
SHUTDOWN=const(12)
DISPLAYTEST=const(15)
font=(0x00,0xFC,0x12,0x11,0x11,0x12,0xFC,0x00)
def max7219(reg,data):
    cs.value(0)
    spi.write(bytes([reg,data]))
    cs.value(1)
def init():
    max7219(DECODEMODE,0)
    max7219(INTENSITY,1)
    max7219(SCANLIMIT,7)
    max7219(SHUTDOWN,1)     
    max7219(DISPLAYTEST,0)  
def show():
    for i in range(8):
        max7219(i+1,font[i])
init()
show()