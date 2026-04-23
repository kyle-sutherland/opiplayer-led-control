import gpiod
import time

# gpiochip0 line offsets for Orange Pi PC Plus (physical -> BCM from gpio readall)
# Physical 12 -> 110 (Red), Physical 16 -> 68 (Green), Physical 18 -> 71 (Blue)
RED_LINE = 110
GREEN_LINE = 68
BLUE_LINE = 71

CHIP = "/dev/gpiochip0"

request_config = {
    RED_LINE: gpiod.LineSettings(direction=gpiod.line.Direction.OUTPUT),
    GREEN_LINE: gpiod.LineSettings(direction=gpiod.line.Direction.OUTPUT),
    BLUE_LINE: gpiod.LineSettings(direction=gpiod.line.Direction.OUTPUT),
}


def color(r: float, g: float, b: float, a: float = 1.0):
    frac = 0.001
    with gpiod.request_lines(
        CHIP, consumer="led-control", config=request_config
    ) as request:
        try:
            while True:
                request.set_value(RED_LINE, gpiod.line.Value.ACTIVE)
                time.sleep(r * a / 3 * frac)
                request.set_value(RED_LINE, gpiod.line.Value.INACTIVE)

                request.set_value(GREEN_LINE, gpiod.line.Value.ACTIVE)
                time.sleep(g * a / 3 * frac)
                request.set_value(GREEN_LINE, gpiod.line.Value.INACTIVE)

                request.set_value(BLUE_LINE, gpiod.line.Value.ACTIVE)
                time.sleep(b * a / 3 * frac)
                request.set_value(BLUE_LINE, gpiod.line.Value.INACTIVE)
        except KeyboardInterrupt:
            request.set_value(RED_LINE, gpiod.line.Value.INACTIVE)
            request.set_value(GREEN_LINE, gpiod.line.Value.INACTIVE)
            request.set_value(BLUE_LINE, gpiod.line.Value.INACTIVE)
        finally:
            request.set_value(RED_LINE, gpiod.line.Value.INACTIVE)
            request.set_value(GREEN_LINE, gpiod.line.Value.INACTIVE)
            request.set_value(BLUE_LINE, gpiod.line.Value.INACTIVE)
