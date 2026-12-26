from pico_i2c_lcd import I2cLcd
import machine

I2C_ADDR = 0x27
LCD_ROWS = 2
LCD_COLS = 16

i2c = machine.I2C(0, sda=machine.Pin(0), scl=machine.Pin(1), freq=400000)
lcd = I2cLcd(i2c, I2C_ADDR, LCD_ROWS, LCD_COLS)
