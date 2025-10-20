from machine import Pin,SPI
from font5x8 import *
cs=Pin(15,Pin.OUT)
spi=SPI(1,10000000)
NOP=const(0)
DECODEMODE=const(9)
INTENSITY=const(10)
SCANLIMIT=const(11)
SHUTDOWN=const(12)
DISPLAYTEST=const(15)
msg="HELP"     
def max7219(index,reg,data):
    cs.value(0)
    for i in range(3,index,-1):
        spi.write(bytes([NOP,0]))
    spi.write(bytes([reg,data]))
    for i in range(index,0,-1):
        spi.write(bytes([NOP,0]))
    cs.value(1)        
def init():
    for i in range(4):
        max7219(i,DECODEMODE,0)
        max7219(i,INTENSITY,1)
        max7219(i,SCANLIMIT,7)
        max7219(i,SHUTDOWN,1)     
        max7219(i,DISPLAYTEST,0)
def clear():
    for i in range(4):
        for j in range(8):
            max7219(i,j+1,0)
def show():
    for i in range(4):
        symbol=font[ord(msg[i])-0x20]
        for j in range(5):        
            max7219(i,j+1,symbol[j])            
init()
clear()
show()
