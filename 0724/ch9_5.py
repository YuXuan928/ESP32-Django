from machine import Pin,SPI
import time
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
buf=[]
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
        for j in range(8):
            b=buf[i*8+j]
            max7219(i,j+1,b)
def shiftLeft():
    temp=buf[0]
    for i in range(n):
        for j in range(8):    
            buf[i*8+j-1]=buf[i*8+j]
    buf[n*8-1]=temp
def mov2buf():
    for i in range(n):
        a=font[ord(msg[i])-0x20]    
        buf.extend(a)
        for j in range(3):
            buf.append(0)
n=len(msg)            
mov2buf()
init()
clear()
while True:
    show()
    shiftLeft()
    time.sleep(0.1)