from microbit import display, Image, button_a, button_b, sleep
import radio

# Initialize radio communication
radio.config(group=42)
radio.on()

# Indicate idle state
display.show("-")

while True:
     # Transmit message
    if button_a.was_pressed():
        radio.send_bytes(b"HELLO")
        display.show("S")

    # Read incoming message
    message = radio.receive_bytes()

    if message == b"HELLO":
        display.show("R")

    if button_b.was_pressed():
        display.show("-")

    sleep(20)