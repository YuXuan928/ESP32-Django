from machine import Pin
import network
import socket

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

led = Pin(5, Pin.OUT,value=0)

gpio_state='OFF'

while True:
	print('wait client')
	client, addr = s.accept()
	#print('get client conn IP=',addr)
  
	led.value(1)
	#print('led 1')
	response = 'hello, MicroPython!'
	client.send('HTTP/1.1 200 OK\n')
	client.send('Content-Type: text/html\n')
	client.send('Connection: close\n\n')
	client.send(response)
	client.close()
	led.value(0)
	print('led 0')
