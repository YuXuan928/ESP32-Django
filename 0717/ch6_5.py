from machine import Pin,RTC
import time
import tm1637
key = False
sw = Pin(27,Pin.IN,Pin.PULL_UP)
tm = tm1637.TM1637(clk=Pin(25), dio=Pin(26))
tm.brightness(1)
rtc = RTC()
n = 0
ms = 0
mode = False
t=(2023,1,15,6,12,0,0,0)
hours = 0
minutes = 0
space=(0,0)
rtc.datetime(t)
while(1):
    t=rtc.datetime()
    hours=t[4]
    minutes=t[5]
    tm.numbers(hours,minutes)    
    if(sw.value()==1):
        while(sw.value()==1):
            time.sleep_ms(10)
            ms=ms+1
            if(ms==200):
                ms=0
                n=n+1
                if(n==3):
                    n=0
                if(n==0):
                    tm.numbers(hours,minutes)
                    time.sleep_ms(200)
                    tm.write(space,pos=0)
                    tm.write(space,pos=2)
                    time.sleep_ms(200)                    
                elif(n==1):
                    mode=True
                    tm.numbers(hours,minutes)
                    time.sleep_ms(200)
                    tm.write(space,pos=0)
                    time.sleep_ms(200)
                elif(n==2):
                    mode=True
                    tm.numbers(hours,minutes)
                    time.sleep_ms(200)
                    tm.write(space,pos=2)
                    time.sleep_ms(200)
        if(mode==False):
            key=True
            if(key==True and n==0):
                key=False
            elif(key==True and n==1):
                key=False
                hours=hours+1
                if(hours==24):
                    hours=0
                rtc.datetime((t[0],t[1],t[2],t[3],hours,minutes,t[6],t[7]))               
            elif(key==True and n==2):
                key=False
                minutes=minutes+1
                if(minutes==60):
                    minutes=0                  
                rtc.datetime((t[0],t[1],t[2],t[3],hours,minutes,t[6],t[7]))   
        else:
             mode=False
    else:
        pass        