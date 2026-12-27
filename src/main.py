from microbit import display, Image, button_a, button_b, sleep

display.show(Image.HAPPY)

while True:
    if button_a.was_pressed():
        display.show(Image.SAD)

    if button_b.was_pressed():
        display.show(Image.HAPPY)

    sleep(20)