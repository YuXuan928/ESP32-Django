from machine import Pin,Timer
from time import sleep
import ubluetooth
import dht
import time
import tm1637
dht11=dht.DHT11(Pin(5))
tm = tm1637.TM1637(clk=Pin(25), dio=Pin(26))
tm.brightness(1)
ble_msg = ""
class BLE():
    def __init__(self, name):
        self.led = Pin(5, Pin.OUT)
        self.timer1 = Timer(0)       
        self.name = name
        self.ble = ubluetooth.BLE()
        self.ble.active(True)
        self.disconnected()
        self.ble.irq(self.ble_irq)
        self.register()
        self.advertiser()   
    def connected(self):
        self.led.value(0)
        self.timer1.deinit()
    def disconnected(self):        
        self.timer1.init(period=100, mode=Timer.PERIODIC, \
                         callback=lambda t: self.led.value(not self.led.value()))     
    def ble_irq(self, event, data):
        global ble_msg
        print('event=',event)
        print('data=',data)
        if event == 1: #_IRQ_CENTRAL_CONNECT:
                       # A central has connected to this peripheral
            self.connected()
        elif event == 2: #_IRQ_CENTRAL_DISCONNECT:
                         # A central has disconnected from this peripheral.
            self.advertiser()
            self.disconnected()       
        elif event == 3: #_IRQ_GATTS_WRITE:
                         # A client has written to this characteristic or descriptor.          
            buffer = self.ble.gatts_read(self.rx)
            ble_msg = buffer.decode('UTF-8').strip()
            print('ble msg=',ble_msg)
    def register(self):        
        # Nordic UART Service (NUS)
        NUS_UUID = '6E400001-B5A3-F393-E0A9-E50E24DCCA9E'
        RX_UUID = '6E400002-B5A3-F393-E0A9-E50E24DCCA9E'
        TX_UUID = '6E400003-B5A3-F393-E0A9-E50E24DCCA9E'           
        BLE_NUS = ubluetooth.UUID(NUS_UUID)
        BLE_RX = (ubluetooth.UUID(RX_UUID), ubluetooth.FLAG_WRITE)
        BLE_TX = (ubluetooth.UUID(TX_UUID), \
                  ubluetooth.FLAG_NOTIFY | ubluetooth.FLAG_READ)           
        BLE_UART = (BLE_NUS, (BLE_TX, BLE_RX,))
        SERVICES = (BLE_UART, )
        ((self.tx, self.rx,), ) = self.ble.gatts_register_services(SERVICES)
    def send(self, data):
        self.ble.gatts_notify(0, self.tx, data + '\n')
    def advertiser(self):
        name = bytes(self.name, 'UTF-8')       
        adv_data = bytearray(b'\x02\x01\x02') + bytearray((len(name)+1 , 0x09)) + name
        self.ble.gap_advertise(100, adv_data)
ble = BLE('ESP32-jack')
def readDHT():
    #dht11.measure()
    #t=dht11.temperature()
    #h=dht11.humidity()
    t=26 #for test
    h=42 #for test
    return(t,h) 
while True:
    (temp,humi)=readDHT()    
    tm.numbers(temp,humi)  
    if ble_msg == 't':
        ble.send('Temp=' + str(temp) + '°C')         
        ble_msg = ''
        print('t=',temp)
    elif ble_msg == 'h':
        ble.send('Humi=' + str(humi) + '%')          
        ble_msg = ''
        print('h=',humi)
    sleep(1)