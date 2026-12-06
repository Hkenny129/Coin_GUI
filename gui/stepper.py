from gpiozero import OutputDevice
from time import sleep

# ────────────────────────────────────────────────
# CONFIG
# ────────────────────────────────────────────────

# Coin order mapping
# index: 0    1    2    3
coin_values = [10,  1,   5,   2]   # HKD

# Motor pin definitions (per your wiring)
motors = [
    [OutputDevice(5),  OutputDevice(6),  OutputDevice(9),  OutputDevice(10)],   # $10
    [OutputDevice(23), OutputDevice(24), OutputDevice(25), OutputDevice(8)],    # $1
    [OutputDevice(7),  OutputDevice(16), OutputDevice(12), OutputDevice(20)],   # $5
    [OutputDevice(21), OutputDevice(19), OutputDevice(26), OutputDevice(13)]    # $2
]

# Half-step sequence (8 patterns)
seq = [
    [1, 0, 0, 0],
    [1, 1, 0, 0],
    [0, 1, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 1, 0],
    [0, 0, 1, 1],
    [0, 0, 0, 1],
    [1, 0, 0, 1]
]

# Tuning
STEPS_PER_COIN = 512
STEP_DELAY = 0.0008


# ────────────────────────────────────────────────
# LOW-LEVEL STEPPER HELPERS
# ────────────────────────────────────────────────

def _step_active_motors(active_indices):
    """One microstep (8 patterns) for all active motors."""
    for pattern in seq:
        for idx in active_indices:
            pins = motors[idx]
            for i in range(4):
                pins[i].value = pattern[i]
        sleep(STEP_DELAY)


def _all_motors_off():
    for motor in motors:
        for pin in motor:
            pin.off()


# ────────────────────────────────────────────────
# PUBLIC FUNCTION TO CALL FROM MAIN
# ────────────────────────────────────────────────

def run_coin_motors(count_10, count_1, count_5, count_2):
    """
    Main-callable function.

    Parameters:
        count_10: number of $10 coins to dispense  → motor 0
        count_1 : number of  $1 coins to dispense  → motor 1
        count_5 : number of  $5 coins to dispense  → motor 2
        count_2 : number of  $2 coins to dispense  → motor 3

    Example from main:
        run_coin_motors(1, 3, 0, 2)
    """
    # Map into list in fixed order [10, 1, 5, 2]
    counts = [count_10, count_1, count_5, count_2]

    # Build active motor list with step counters
    active = []
    for i, num in enumerate(counts):
        if num > 0:
            active.append({"idx": i, "steps_remaining": num * STEPS_PER_COIN})

    if not active:
        print("No coins requested, no motors will run.")
        return

    total_value = sum(counts[i] * coin_values[i] for i in range(4))
    print(f"開始出幣：{total_value} HKD → {counts} (10,1,5,2)")

    try:
        while any(m["steps_remaining"] > 0 for m in active):
            still_running = [m["idx"] for m in active if m["steps_remaining"] > 0]
            if not still_running:
                break

            _step_active_motors(still_running)

            for m in active:
                if m["steps_remaining"] > 0:
                    m["steps_remaining"] -= 1

        print("出幣完成！")
    finally:
        _all_motors_off()


# ────────────────────────────────────────────────
# EXAMPLE MAIN PROGRAM (USER INPUT)
# ────────────────────────────────────────────────

if __name__ == "__main__":
    try:
        print("=== 投幣數量輸入 ===")
        c10 = int(input("請輸入 $10 硬幣數量: "))
        c1  = int(input("請輸入  $1 硬幣數量: "))
        c5  = int(input("請輸入  $5 硬幣數量: "))
        c2  = int(input("請輸入  $2 硬幣數量: "))

        run_coin_motors(c10, c1, c5, c2)

    except KeyboardInterrupt:
        print("\n使用者中斷")

    finally:
        print("清理所有 GPIO...")
        _all_motors_off()
        print("GPIO 已安全關閉")