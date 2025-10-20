# 若重新執行出現錯誤，要按開發板reset斷開原本的wifi連線
import network
import socket
from machine import Pin
ssid='Web406'
pwd='1qaz@wsx'
wifi = network.WLAN(network.STA_IF)
if not wifi.isconnected():
    print('connecting to network...')
    wifi.active(True)
    wifi.connect(ssid, pwd)
    while not wifi.isconnected():
        pass
print(wifi.ifconfig())
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('', 80))
s.listen(5)
led = Pin(5, Pin.OUT)
led.value(0)
gpio_state='OFF'


with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

while True:
  client, addr = s.accept()
  print('Got a connection from %s' % str(addr))
  request = client.recv(1024)
  request = str(request)
  #print('request',request)
  led_on = request.find('/?led=on')
  led_off = request.find('/?led=off')
  led2 = request.find('/?led2')
  
  if led_on == 6:
    led.value(0)
    html = html.replace("OFF","ON")
    print('led_on')
  if led_off == 6:
    led.value(1)
    html = html.replace("ON","OFF")
    print('led_off')
  if led2 == 6:
    if(led.value() == 1):
        led.value(0)
        html = html.replace("OFF","ON")
        print('led_off')
    else:
        led.value(1)
        html = html.replace("ON","OFF")
        print('led_on')
    
  #response = web_page()
  response = html
  client.send('HTTP/1.1 200 OK\n')
  client.send('Content-Type: text/html\n')
  client.send('Connection: close\n\n')
  client.sendall(response)
  client.close()