from microbit import display, Image, button_a, button_b, sleep, running_time
import radio

# Communication states
IDLE = 0
WAIT_ACK = 1
SUCCESS = 2
TIMEOUT = 3

# Timing configuration
TIMEOUT_MS = 500 
POLL_INTERVAL_MS = 20

# Radio configuration
RADIO_GROUP = 42

# Initialize radio communication
radio.config(group=RADIO_GROUP)
radio.on()

# Initialize communication variables
state = IDLE
start_time = 0

# Indicate idle state
display.show("-")

while True:
    # Transmit message
    if button_a.was_pressed():
        if state == IDLE:
            radio.send_bytes(b"HELLO")
            start_time = running_time()
            state = WAIT_ACK
            display.show("S")
  
    # Read incoming message
    message = radio.receive_bytes()

    # Check communication timeout
    if state == WAIT_ACK:
        elapsed_time = running_time() - start_time

        if elapsed_time >= TIMEOUT_MS:
            state = TIMEOUT
            display.show(Image.NO)

    # Process incoming message
    if message == b"HELLO":
        radio.send_bytes(b"ACK")

        if state == IDLE:
            display.show("R")   

    elif message == b"ACK":
        if state == WAIT_ACK:
            state = SUCCESS
            display.show(Image.YES)

    # Reset communication state
    if button_b.was_pressed():
        state = IDLE
        start_time = 0
        display.show("-")

    # Polling delay
    sleep(POLL_INTERVAL_MS)