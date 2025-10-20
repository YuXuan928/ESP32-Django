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
seconds = 0
month = 0
day = 0
toggle = False
space=(0,0)
rtc.datetime(t)
while(1):
    t=rtc.datetime()
    month=t[1]
    day=t[2]
    hours=t[4]
    minutes=t[5]
    if(t[6]%5==0 and seconds!=t[6] and n==0):
        seconds=t[6]
        toggle=not toggle
    if(toggle==True):    
        tm.numbers(month,day,False)
    else:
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
                    if(toggle==True):
                        tm.numbers(month,day)
                    else:
                        tm.numbers(hours,minutes)                        
                    time.sleep_ms(200)
                    tm.write(space,pos=0)
                    tm.write(space,pos=2)
                    time.sleep_ms(200)                    
                elif(n==1):
                    mode=True
                    if(toggle==True):
                        tm.numbers(month,day)
                    else:
                        tm.numbers(hours,minutes)                        
                    time.sleep_ms(200)
                    tm.write(space,pos=0)
                    time.sleep_ms(200)
                elif(n==2):
                    mode=True
                    if(toggle==True):
                        tm.numbers(month,day)
                    else:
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
                if(toggle==True):
                    month=month+1
                    if(month==13):
                        month=0
                    rtc.datetime((t[0],month,t[2],t[3],t[4],t[5],t[6],t[7]))    
                else:
                    hours=hours+1
                    if(hours==24):
                        hours=0                    
                    rtc.datetime((t[0],t[1],t[2],t[3],hours,t[5],t[6],t[7]))               
            elif(key==True and n==2):
                key=False
                if(toggle==True):
                    day=day+1
                    if(day==31):
                        day=0
                    rtc.datetime((t[0],t[1],day,t[3],t[4],t[5],t[6],t[7]))    
                else:
                    minutes=minutes+1
                    if(minutes==60):
                        minutes=0                    
                    rtc.datetime((t[0],t[1],t[2],t[3],t[4],minutes,t[6],t[7]))   
        else:
             mode=False
    else:
        pass        