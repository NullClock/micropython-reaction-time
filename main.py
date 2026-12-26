from machine import Pin
import utime
import urandom
from hlcd import lcd

button = Pin(5, Pin.IN, Pin.PULL_UP)

MIN_DELAY_MS = 1500
MAX_DELAY_MS = 4000
TIMEOUT_MS = 3000


def pressed():
    return button.value() == 0


def wait_release():
    while pressed():
        utime.sleep_ms(10)
    utime.sleep_ms(50)  # debounce


def show(line1, line2=""):
    lcd.clear()
    lcd.move_to(0, 0)
    lcd.putstr(line1[:16])
    lcd.move_to(0, 1)
    lcd.putstr(line2[:16])


def random_wait(ms):
    """Wait ms milliseconds. Returns False if the button was pressed early."""
    end = utime.ticks_add(utime.ticks_ms(), ms)
    while utime.ticks_diff(end, utime.ticks_ms()) > 0:
        if pressed():
            return False
        utime.sleep_ms(5)
    return True


def play_round(best):
    show("Get ready...", "Best: " + (str(best) + " ms" if best else "--"))
    wait_release()

    if not random_wait(urandom.randint(MIN_DELAY_MS, MAX_DELAY_MS)):
        show("Too early!", "Hold to retry")
        wait_release()
        return None

    show("PRESS NOW!")
    start = utime.ticks_ms()
    while not pressed():
        if utime.ticks_diff(utime.ticks_ms(), start) > TIMEOUT_MS:
            show("Too slow!", "Hold to retry")
            wait_release()
            return None
        utime.sleep_ms(1)

    reaction = utime.ticks_diff(utime.ticks_ms(), start)
    wait_release()
    return reaction


def main():
    lcd.backlight_on()
    best = None
    show("Reaction Game", "Press to start")
    wait_release()

    while True:
        while not pressed():
            utime.sleep_ms(10)
        wait_release()

        result = play_round(best)
        if result is not None:
            if best is None or result < best:
                best = result
                show("New best!", str(result) + " ms")
            else:
                show("Reaction time", str(result) + " ms")
            utime.sleep_ms(1500)
            show("Press to play", "Best: " + str(best) + " ms")
        else:
            utime.sleep_ms(1000)
            show("Press to play", "Best: " + (str(best) + " ms" if best else "--"))


main()
