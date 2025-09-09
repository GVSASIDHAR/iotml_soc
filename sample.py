import serial
import paho.mqtt.client as mqtt
import time

# MQTT Setup
client = mqtt.Client()
client.connect('broker.hivemq.com', 1883)
print("[✓] Connected to MQTT Broker")

# Serial Setup: Replace 'Core 0' with actual port (e.g., '/dev/ttyUSB0' or 'COM3')
ser = serial.Serial('/dev/cu.usbserial-0001', 115200, timeout=1)

try:
    while True:
        data = ser.readline().decode('utf-8').strip()  # Clean up the data

        if data:
            print(f"[Serial Data] {data}")

            # Publish only valid expected values
            if data in ['OBJECT_DETECTED', 'NO_OBJECT']:
                client.publish('IOTRIX/data', data)
                print("[✓] Data Published")
            else:
                print("[!] Invalid Data:", data)

        time.sleep(0.1)  # Avoid busy waiting

except KeyboardInterrupt:
    print("\n[!] Program Interrupted by User")

finally:
    ser.close()
    print("[✓] Serial port closed")