from machine import Pin,I2C,RTC,TouchPad
from lcd_api import LcdApi
from i2c_lcd import I2cLcd
import time
sw1 = TouchPad(Pin(12))
sw2 = TouchPad(Pin(14))
sw3 = TouchPad(Pin(27))
I2C_ADDR = 0x27
Rows = 2
Columns = 16
xPos = 6
yPos = 0
func = False
t1 = (2023,3,8,0,20,50,0,0)
t2 = [0,0,0,0,0,0,0,0]
rtc = RTC()
i2c = I2C(1, freq=400000)     
lcd = I2cLcd(i2c, I2C_ADDR, Rows, Columns)   
""""""
def disp_date_time(now):
    lcd.move_to(3,0)
    lcd.putstr("20")
    for i in range(3): 
        lcd.putchar(chr(now[i]%100//10+0x30))
        lcd.putchar(chr(now[i]%100%10+0x30))
        if(i < 2):
            lcd.putchar('-')
    lcd.move_to(4,1)        
    for i in range(4,7): 
        lcd.putchar(chr(now[i]//10+0x30))
        lcd.putchar(chr(now[i]%10+0x30))
        if(i < 6):
            lcd.putchar(':')
def save_date_time(now):
    for i in range(8):
        t2[i]=now[i]
""""""
rtc.datetime(t1)
lcd.clear()
while True:
    if(sw1.read()<250):
        time.sleep_ms(200)
        func = not func
        if(func==True):
            xPos=6
            yPos=0
            lcd.move_to(xPos,yPos)
            lcd.show_cursor()
        else:
            lcd.hide_cursor()
    elif(sw2.read()<250):
        time.sleep_ms(200)
        if(func==True):
            xPos = xPos + 3
            if(yPos==0 and xPos==15):
                xPos = 5
                yPos = 1
            elif(yPos==1 and xPos==14):
                xPos = 6
                yPos = 0
            lcd.move_to(xPos,yPos)     
    elif(sw3.read()<250):
        time.sleep_ms(200)     
        if(yPos==0 and xPos==6):
            t2[0] = t2[0] + 1
            if(t2[0]>2050):
                t2[0] = 2000
        elif(yPos==0 and xPos==9):
            t2[1] = t2[1] + 1
            if(t2[1]>12):
                t2[1] = 1
        elif(yPos==0 and xPos==12):
            t2[2] = t2[2] + 1
            if(t2[2]>31):
                t2[2] = 1
        elif(yPos==1 and xPos==5):
            t2[4] = t2[4] + 1
            if(t2[4]>23):
                t2[4] = 0
        elif(yPos==1 and xPos==8):
            t2[5] = t2[5] + 1
            if(t2[5]>59):
                t2[5] = 0
        elif(yPos==1 and xPos==11):
            t2[6] = t2[6] + 1
            if(t2[6]>59):
                t2[6]=0
        rtc.datetime(tuple(t2))
        now=rtc.datetime()
        disp_date_time(now)
        lcd.move_to(xPos,yPos)
    if(func==False):       
        now=rtc.datetime()
        save_date_time(now)
        disp_date_time(now)