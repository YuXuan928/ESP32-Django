from machine import Pin,Timer
from time import sleep_ms
import ubluetooth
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
led = Pin(5, Pin.OUT)
but = Pin(0, Pin.IN, Pin.PULL_UP)
ble = BLE('ESP32BLE')
def buttons_irq(pin):
    stat=not led.value()
    led.value(stat)
    ble.send('LED is ON.' if led.value() else 'LED is OFF')
but.irq(trigger=Pin.IRQ_FALLING, handler=buttons_irq)
print('ble ready')
while True:
    if ble_msg == '0':
        led.value(1)
        ble.send('LED is OFF')         
        ble_msg = ''     
    elif ble_msg == '1':
        led.value(0)
        ble.send('LED is ON.')         
        ble_msg = ''       
    sleep_ms(100)