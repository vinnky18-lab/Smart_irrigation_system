# Smart Irrigation System in Python (Raspberry Pi)
# Components: Soil Moisture Sensor, Relay Module, Water Pump, Raspberry Pi

import RPi.GPIO as GPIO
import time
import random  # For simulation if sensor not connected

# Pin setup
sensor_pin = 0   # Replace with actual ADC channel if using MCP3008
relay_pin = 17   # GPIO pin for relay

GPIO.setmode(GPIO.BCM)
GPIO.setup(relay_pin, GPIO.OUT)
GPIO.output(relay_pin, GPIO.HIGH)  # Pump OFF initially

# Threshold for soil moisture (adjust after calibration)
threshold = 500

def read_soil_moisture():
    # Replace this with actual ADC read code if using MCP3008
    # Example: adc_value = read_adc(sensor_pin)
    adc_value = random.randint(300, 700)  # Simulated value
    return adc_value

try:
    while True:
        moisture_value = read_soil_moisture()
        print("Soil Moisture Value:", moisture_value)

        if moisture_value < threshold:
            # Soil is dry → turn ON pump
            GPIO.output(relay_pin, GPIO.LOW)
            print("Soil Dry → Pump ON")
        else:
            # Soil is wet → turn OFF pump
            GPIO.output(relay_pin, GPIO.HIGH)
            print("Soil Wet → Pump OFF")

        time.sleep(2)

except KeyboardInterrupt:
    print("Program stopped by user")
    GPIO.cleanup()
