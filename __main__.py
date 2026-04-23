import gpiod
import time
from gpiod.line import Direction, Edge, Value, Bias

# gpiochip0 line offsets for Orange Pi PC Plus (use `gpio readall` to find yours)
CLK_PIN = 20
DT_PIN = 10
SW_PIN = 9

CHIP = "/dev/gpiochip0"


def main():
    clk_dt_config = {
        CLK_PIN: gpiod.LineSettings(
            direction=Direction.INPUT,
            edge_detection=Edge.BOTH,
        ),
        DT_PIN: gpiod.LineSettings(direction=Direction.INPUT),
    }
    sw_config = {
        SW_PIN: gpiod.LineSettings(
            direction=Direction.INPUT,
            edge_detection=Edge.FALLING,
            bias=Bias.PULL_UP,
        ),
    }

    counter = 0

    print(f"Monitoring encoder + SW on lines {CLK_PIN}, {DT_PIN}, {SW_PIN}")

    with (
        gpiod.request_lines(CHIP, consumer="encoder", config=clk_dt_config) as enc,
        gpiod.request_lines(CHIP, consumer="encoder-sw", config=sw_config) as sw,
    ):
        last_clk_state = enc.get_value(CLK_PIN)
        last_sw_time = 0.0

        try:
            while True:
                if sw.wait_edge_events(timeout=0.01):
                    sw.read_edge_events()
                    now = time.monotonic()
                    if now - last_sw_time > 0.2:
                        counter = 0
                        print(f"Button pressed — counter reset to {counter}")
                        last_sw_time = now

                if enc.wait_edge_events(timeout=0.01):
                    enc.read_edge_events()

                    curr_clk = enc.get_value(CLK_PIN)
                    curr_dt = enc.get_value(DT_PIN)

                    if curr_clk != last_clk_state:
                        if curr_dt != curr_clk:
                            counter += 1
                            direction = "CW"
                        else:
                            counter -= 1
                            direction = "CCW"

                        print(f"{direction} | Counter: {counter}")
                        last_clk_state = curr_clk

        except KeyboardInterrupt:
            print("\nExiting...")


if __name__ == "__main__":
    main()
