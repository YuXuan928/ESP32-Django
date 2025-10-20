from machine import Pin,SPI,TouchPad
import time
#sw=Pin(5,Pin.IN,Pin.PULL_UP)
sw=TouchPad(Pin(27))
cs=Pin(15,Pin.OUT)
spi=SPI(1,10000000)
DECODEMODE=const(9)
INTENSITY=const(10)
SCANLIMIT=const(11)
SHUTDOWN=const(12)
DISPLAYTEST=const(15)
fun=0
font=[0x00,0xFC,0x12,0x11,0x11,0x12,0xFC,0x00]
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
def shiftLeft():
    temp=font[0]
    for i in range(7):
        font[i]=font[i+1]
    font[7]=temp
def shiftRight():
    temp=font[7]
    for i in range(6,-1,-1):
        font[i+1]=font[i]
    font[0]=temp   
init()
show()
while True:
    if(sw.read()<250):
        time.sleep_ms(200)
        while(sw.read()<250):
            time.sleep_ms(200)
        fun=fun+1
        if(fun>2):
            fun=0
    if(fun==0):
        pass
    elif(fun==1):
        shiftLeft()
        show()
        time.sleep(1)
    elif(fun==2):
        shiftRight()
        show()
        time.sleep(1)