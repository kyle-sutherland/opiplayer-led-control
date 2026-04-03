from OPi import GPIO
import time

# Pin mapping for Orange Pi PC
# Using physical pins: Red=11, Green=13, Blue=15
RED_PIN = 11
GREEN_PIN = 13
BLUE_PIN = 15

GPIO.setmode(GPIO.BOARD)
GPIO.setup([RED_PIN, GREEN_PIN, BLUE_PIN], GPIO.OUT)


def main():
    try:
        while True:
            # Turn on Red
            GPIO.output(RED_PIN, GPIO.HIGH)
            time.sleep(1)
            GPIO.output(RED_PIN, GPIO.LOW)

            # Turn on Green
            GPIO.output(GREEN_PIN, GPIO.HIGH)
            time.sleep(1)
            GPIO.output(GREEN_PIN, GPIO.LOW)

            # Turn on Blue
            GPIO.output(BLUE_PIN, GPIO.HIGH)
            time.sleep(1)
            GPIO.output(BLUE_PIN, GPIO.LOW)
    finally:
        GPIO.cleanup()


if __name__ == "__main__":
    main()
