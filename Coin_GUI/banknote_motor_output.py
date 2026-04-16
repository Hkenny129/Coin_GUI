import serial
import time

arduino = serial.Serial('/dev/ttyACM0', 9600, timeout=1)
time.sleep(2)


def dispense_banknotes(count10, count20, count50, count100, count500, count1000):
    # Create a single string like "3,1,1,0,0,0"
    cmd = f"{count10},{count20},{count50},{count100},{count500},{count1000}\n"

    arduino.reset_input_buffer()
    arduino.reset_output_buffer()

    print("Sending Batch Order:", cmd.strip())
    arduino.write(cmd.encode())
    arduino.flush()

    start_time = time.time()

    # Calculate timeout based on the motor that has to dispense the MOST bills.
    # If one motor needs 3 bills, the whole process will take at least 3 * 40 seconds.
    max_bills = max([count10, count20, count50, count100, count500, count1000])
    timeout_duration = 40 * max_bills

    if max_bills == 0:
        return True  # Nothing to dispense

    while True:
        if arduino.in_waiting:
            line = arduino.readline().decode('utf-8', errors='ignore').strip()
            if line:
                print("Arduino:", line)

            if line == "DONE":
                time.sleep(2)
                print("All banknotes dispensed successfully!")
                return True

            if "ERROR" in line:
                print("Arduino returned an ERROR!")
                return False

        # Timeout protection
        if time.time() - start_time > timeout_duration:
            print(f"Timeout! Arduino took longer than {timeout_duration} seconds.")
            return False