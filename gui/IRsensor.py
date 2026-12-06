from gpiozero import DigitalInputDevice
from signal import pause
import time
import threading

# ================== CONFIG ==================
COIN_TYPES = ["coins_1", "coins_2", "coins_5", "coins_10"]
GPIO_PINS   = [17, 18, 27, 22]          # BCM numbers

DEBOUNCE_SEC     = 0.010               # 10 ms - start here for fast coins
COOLDOWN_SEC     = 0.050               # 50 ms lockout after count (anti-double)

# Set to False to count when coin LEAVES the sensor (end of pulse) → often best for speed
COUNT_ON_ACTIVATED = False

# ================== STATE ==================
counts = {coin: 0 for coin in COIN_TYPES}
last_detect_time = {coin: 0.0 for coin in COIN_TYPES}

print_lock = threading.Lock()

# ================== HANDLER ==================
def make_handler(coin):
    def on_event():
        now = time.time()
        if now - last_detect_time[coin] < COOLDOWN_SEC:
            return  # too soon → ignore (prevents bounce / shine doubles)

        last_detect_time[coin] = now
        counts[coin] += 1

        with print_lock:
            print(f"🪙  {coin.upper():<8} detected!  Count: {counts[coin]}")
            print("   Totals → " + " | ".join(f"{k}: {v}" for k,v in counts.items()))
            print("-" * 45)

    return on_event

# ================== SETUP SENSORS ==================
sensors = {}

print("Initializing sensors...\n")

for coin, pin in zip(COIN_TYPES, GPIO_PINS):
    try:
        sensor = DigitalInputDevice(
            pin=pin,
            pull_up=True,          # Internal pull-up → HIGH idle, LOW = detected
            bounce_time=DEBOUNCE_SEC
            # NO active_state → gpiozero sets it correctly with pull_up=True
        )

        handler = make_handler(coin)

        if COUNT_ON_ACTIVATED:
            sensor.when_activated = handler    # count on falling edge (coin appears)
        else:
            sensor.when_deactivated = handler  # count on rising edge (coin passed)

        sensors[coin] = sensor

        # Quick debug: show initial state
        time.sleep(0.1)  # tiny settle time
        state = "DETECTED (LOW)" if sensor.is_active else "IDLE (HIGH)"
        print(f"  {coin:<10} GPIO {pin:2} → {state}    is_active={sensor.is_active}")

    except Exception as e:
        print(f"Error on {coin} (GPIO {pin}): {e}")
        raise

print("\nAll sensors initialized OK!")
print(f"  Debounce: {DEBOUNCE_SEC*1000:.0f} ms   Cooldown: {COOLDOWN_SEC*1000:.0f} ms")
print(f"  Counting on: {'Activated (coin appears)' if COUNT_ON_ACTIVATED else 'Deactivated (coin passed)'}")
print("\n" + "="*50)
print("     DROP COINS NOW!  Press Ctrl+C to stop & see final totals")
print("="*50 + "\n")

# ================== RUN ==================
try:
    pause()
except KeyboardInterrupt:
    print("\n" + "="*40)
    print("Stopped. Final coin counts:")
    for coin, cnt in counts.items():
        print(f"  {coin:10} : {cnt}")
    print("="*40)
    print("Goodbye! 🪙")
