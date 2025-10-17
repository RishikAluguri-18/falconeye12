# src/control/rover_control.py
# Jetson GPIO control placeholder for rover motors
try:
    import Jetson.GPIO as GPIO
except ImportError:
    GPIO = None

class MotorDriver:
    def __init__(self):
        if GPIO:
            GPIO.setmode(GPIO.BOARD)
            print("🟢 Jetson GPIO initialized.")
        else:
            print("🟡 Running in simulation mode (no GPIO).")

    def move_forward(self):
        print("🚗 Moving forward")

    def move_backward(self):
        print("⬅️ Moving backward")

    def turn_left(self):
        print("↩️ Turning left")

    def turn_right(self):
        print("↪️ Turning right")

    def stop(self):
        print("🛑 Stopped")
