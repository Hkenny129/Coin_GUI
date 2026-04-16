from gpiozero import DigitalInputDevice 
import time 
import threading 
 
COIN_TYPES = ["coins_1", "coins_2", "coins_5", "coins_10"]  # matches your UI 
GPIO_PINS   = [17, 18, 27, 22] 
 
class CoinCounter: 
    def __init__(self): 
        self.counts = {coin: 0 for coin in COIN_TYPES} 
        self._sensors = {} 
        self._lock = threading.Lock() 
        self._running = False 
 
    def start(self): 
        if self._running: return 
         
        for coin, pin in zip(COIN_TYPES, GPIO_PINS): 
            sensor = DigitalInputDevice(pin=pin, pull_up=True, bounce_time=0.01) 
            sensor.when_deactivated = lambda c=coin: self._on_coin(c)  # count when coin passes 
            self._sensors[coin] = sensor 
        self._running = True 
        print("Sensors started") 
 
    def stop(self): 
        for sensor in self._sensors.values(): 
            sensor.close() 
        self._sensors.clear() 
        self._running = False 
 
    def _on_coin(self, coin): 
        with self._lock: 
            self.counts[coin] += 1 
 
    def get_counts(self): 
        with self._lock: 
            return dict(self.counts) 
 
    def reset(self): 
        with self._lock: 
            for k in self.counts: 
                self.counts[k] = 0