import serial
import time

arduino = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)
time.sleep(2)

while True:
  input("press Enter to move motor...")

  arduino.write(b'1\n')
  print("Sent : 1")

  while True:

    if arduino.in_waiting:
      line = arduino.readline().decode().strip()
      print("Arduino:", line)

      if line =="DONE":
        break
