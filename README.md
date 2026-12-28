# micro:bit RadioLab

An experimental embedded systems project investigating wireless
communication, reliability and performance using two BBC micro:bit
V1 development boards.

**Current version:** v0.2.0  
**Project status:** Active development  
**Programming language:** MicroPython

![Successful radio acknowledgement](docs/images/v0.2.0/ack-a-to-b.jpg)

*Bidirectional radio communication with application-level
acknowledgement between two physical micro:bit V1 boards.*

[Timeout demonstration](docs/videos/v0.2.0/timeout-demo.mp4) |
[Concurrent transmission demonstration](docs/videos/v0.2.0/simultaneous-transmission.mp4) |
[Functional test report](docs/test-report-v0.2.0.md) |
[Source code](src/main.py)

## Overview

micro:bit RadioLab is an incremental embedded systems project
designed to investigate wireless communication between
microcontroller-based devices.

The current implementation establishes bidirectional radio
communication between two independent nodes running identical
firmware.

An application-level acknowledgement mechanism and non-blocking
timeout management are implemented using a finite state machine
(FSM).

The firmware enables each node to initiate transmissions,
acknowledge incoming messages and detect missing acknowledgements
within a configurable timeout period.

Future versions will introduce timestamped event logging,
transaction identification, automated performance measurements
and computer-based data acquisition and analysis.

## Objectives

- Establish bidirectional wireless communication.
- Measure round-trip communication latency.
- Evaluate packet loss and communication reliability.
- Investigate the relationship between distance and signal strength.
- Analyze the influence of transmission power.
- Develop a computer-based monitoring and data logging system.

## Current Features

- Bidirectional 2.4 GHz radio communication.
- Identical firmware for both communication nodes.
- Button-triggered message transmission.
- Automatic message acknowledgement (ACK).
- Finite state machine (FSM) for communication management.
- Configurable, non-blocking acknowledgement timeout.
- Prevention of overlapping outgoing transactions.
- Incoming message handling during pending transactions.
- Visual communication status through the integrated LED matrix.
- Manual communication state reset.

## System Architecture

### Hardware Architecture

```mermaid
flowchart TD
    PC["Computer"]
    A["Node A - micro:bit V1"]
    B["Node B - micro:bit V1"]

    PC ---|USB Programming| A
    PC ---|USB Programming| B
    A <-->|2.4 GHz Radio| B
```

Both nodes operate independently after programming and
can be powered through USB or external battery packs.

The computer is used for firmware development and deployment.

### Firmware Architecture

Each communication node implements a finite state machine
consisting of four communication states.

```mermaid
stateDiagram-v2
    [*] --> IDLE

    IDLE --> WAIT_ACK : Button A pressed
    WAIT_ACK --> SUCCESS : ACK accepted
    WAIT_ACK --> TIMEOUT : Timeout reached

    WAIT_ACK --> IDLE : Button B pressed
    SUCCESS --> IDLE : Button B pressed
    TIMEOUT --> IDLE : Button B pressed
```

| State | Description |
|-------|-------------|
| IDLE | Ready to initiate a transmission |
| WAIT_ACK | Waiting for acknowledgement |
| SUCCESS | Acknowledgement accepted |
| TIMEOUT | Acknowledgement deadline expired |

Incoming HELLO messages are acknowledged independently
of the current communication state.

Additional transmission requests are ignored while the
node is outside the IDLE state.

Timeout detection is implemented using elapsed time
measurements, allowing the main loop to continue processing
incoming messages and button events.

## Hardware Requirements

| Component | Quantity | Purpose |
|-----------|----------|---------|
| BBC micro:bit V1 | 2 | Wireless communication nodes |
| Micro-USB data cable | 2 | Programming and USB power |
| Computer | 1 | Development and testing |
| Battery pack (optional) | 2 | Standalone operation |

## Software and Development Tools

- MicroPython for BBC micro:bit V1
- micro:bit Python Editor
- Visual Studio Code
- Git
- GitHub Desktop

## Radio Configuration

| Parameter | Value |
|-----------|-------|
| Frequency band | 2.4 GHz |
| Channel | 7 |
| Radio group | 42 |
| Transmission power | 0 dBm |
| Data rate | 1 Mbps |
| Request payload | HELLO |
| Request payload size | 5 bytes |
| Acknowledgement payload | ACK |
| Acknowledgement payload size | 3 bytes |
| Acknowledgement timeout | 500 ms |
| Polling delay | 20 ms |

The radio group, acknowledgement timeout and polling delay
are configurable through constants defined in `src/main.py`.

The radio channel, transmission power and data rate use
the default MicroPython radio configuration.

## Communication Protocol

The application implements a request–acknowledgement
protocol using two message types.

| Message | Payload | Purpose |
|---------|---------|---------|
| Request | `HELLO` | Initiate a communication transaction |
| Acknowledgement | `ACK` | Acknowledge reception of a request |

### Successful Communication

```mermaid
sequenceDiagram
    participant A as Node A
    participant B as Node B

    Note over A: Button A pressed
    A->>B: HELLO
    Note over A: WAIT_ACK
    Note over B: Request received
    B-->>A: ACK
    Note over A: SUCCESS
```

The transmitting node sends a HELLO message and enters
the WAIT_ACK state.

The receiving node automatically responds with an ACK.

If the acknowledgement is processed before the timeout
deadline, the transmitting node enters the SUCCESS state.

### Communication Timeout

```mermaid
sequenceDiagram
    participant A as Node A
    participant B as Node B

    Note over A: Button A pressed
    A-xB: HELLO
    Note over A: WAIT_ACK
    Note over B: Receiver unavailable
    Note over A: 500 ms deadline reached
    Note over A: TIMEOUT
```

If no acknowledgement is accepted before the configured
deadline, the transmitting node enters the TIMEOUT state.

The timeout mechanism does not distinguish between a lost
request, a lost acknowledgement or an unavailable receiver.

Automatic retransmission and transaction identification
are not implemented in the current version.

## Installation

1. Download or clone this repository.
2. Open the micro:bit Python Editor.
3. Copy the contents of `src/main.py` into the editor.
4. Download the generated HEX firmware.
5. Connect a micro:bit V1 through USB.
6. Copy the HEX file to the MICROBIT drive.
7. Wait for programming to complete.
8. Repeat the procedure for the second board using
   the same firmware.

[Official micro:bit Python Editor](https://python.microbit.org/)

## Operating Instructions

Both nodes run identical firmware and can independently
initiate or acknowledge communication requests.

### Button Functions

| Button | Function |
|--------|----------|
| A | Initiate a transmission when in IDLE |
| B | Reset the local communication state to IDLE |

### LED Matrix Indicators

| Display | Meaning | Communication state |
|---------|---------|---------------------|
| - | Ready for transmission | IDLE |
| S | Request transmitted, awaiting acknowledgement | WAIT_ACK |
| R | Incoming request received and acknowledged | IDLE |
| ✓ | Acknowledgement accepted | SUCCESS |
| X | Acknowledgement timeout | TIMEOUT |

### Basic Operation

1. Power on both boards.
2. Verify that both displays show the idle indicator.
3. Press button A on either board.
4. Observe the acknowledgement indicator on the transmitting node.
5. Observe the reception indicator on the receiving node.
6. Press button B to reset the transmitting node before
   initiating another transaction.

### Timeout Demonstration

1. Power off one of the boards.
2. Press button A on the remaining board while in IDLE.
3. Observe the transmission indicator (S).
4. Wait for the timeout indicator (X).
5. Restore power to the second board.
6. Reset the transmitting node using button B.
7. Repeat the transmission to verify communication recovery.

Additional transmission requests are ignored while the
local node is in WAIT_ACK, SUCCESS or TIMEOUT.

Incoming requests are acknowledged regardless of the
current communication state.

## Experimental Results

### v0.2.0 — Acknowledgements and Timeout Management

Functional validation was performed indoors using two
physical BBC micro:bit V1 boards powered by battery packs.

The experimental evaluation included acknowledgement
handling, timeout detection, communication state transitions,
manual reset and communication recovery.

| Metric | Result |
|--------|--------|
| Functional test cases | 10 |
| Passed | 10 |
| Failed | 0 |
| Functional test pass rate | 100% |
| Concurrent transmission attempts | 20 |
| Both nodes reached SUCCESS | 20/20 |
| Observed concurrent transmission timeouts | 0 |

### Hardware Validation

| Node A to Node B | Node B to Node A |
|:----------------:|:----------------:|
| ![A to B](docs/images/v0.2.0/ack-a-to-b.jpg) | ![B to A](docs/images/v0.2.0/ack-b-to-a.jpg) |
| Node A receives acknowledgement | Node B receives acknowledgement |

Both communication directions were successfully demonstrated
on physical hardware.

The experimental results represent a limited functional
evaluation under the specified test conditions.

Manual concurrent transmission attempts do not guarantee
simultaneous radio transmission or establish collision immunity.

### Test Reports

| Version | Experimental validation |
|---------|-------------------------|
| v0.1.0 | [Basic bidirectional communication](docs/test-report-v0.1.0.md) |
| v0.2.0 | [Acknowledgement and timeout management](docs/test-report-v0.2.0.md) |


## Known Limitations

- No automatic retransmission following a timeout.
- No packet sequence numbering.
- No unique sender or receiver identification.
- No duplicate packet detection.
- No association between acknowledgements and individual requests.
- No collision avoidance mechanism.
- Only one pending outgoing transaction per node.
- Manual reset required following SUCCESS or TIMEOUT.
- Polling-dependent timeout detection.
- No automated performance measurements or event logging.

The current implementation cannot distinguish an acknowledgement
belonging to a previous transaction from one belonging to the
current transaction.

## Repository Structure

| Location | Description |
|----------|-------------|
| src/ | Embedded application source code |
| docs/ | Technical documentation and test reports |
| docs/images/ | Hardware photographs |
| docs/videos/ | Experimental demonstrations |
| README.md | Project overview and instructions |

## Version History

| Version | Main functionality | Validation |
|---------|--------------------|------------|
| v0.1.0 | Basic bidirectional radio communication | 7/7 functional tests passed |
| v0.2.0 | Acknowledgements, timeout management and finite state machine | 10/10 functional tests passed |

### v0.1.0

- Bidirectional wireless communication.
- Button-triggered message transmission.
- LED matrix reception and transmission indicators.
- Manual hardware validation.

### v0.2.0

- Application-level acknowledgement mechanism.
- Finite state machine implementation.
- Non-blocking timeout management.
- Communication state reset and recovery.
- Concurrent transmission experiments.
- Expanded hardware validation and technical documentation.

## Development Roadmap

| Version | Functionality | Status |
|---------|---------------|--------|
| v0.1.0 | Basic bidirectional radio communication | Completed |
| v0.2.0 | Acknowledgements and timeout management | Validated |
| v0.3.0 | Timestamped serial event logging | Planned |
| v0.4.0 | Packet sequence numbering and transaction identification | Planned |
| v0.5.0 | Automatic retransmission and duplicate detection | Planned |
| v0.6.0 | Round-trip latency and signal strength measurements | Planned |
| v0.7.0 | Computer-based data acquisition and CSV logging | Planned |
| v0.8.0 | Automated communication testing | Planned |
| v0.9.0 | Real-time monitoring and data visualisation | Planned |
| v1.0.0 | Integrated wireless communication testing platform | Planned |

The roadmap is subject to revision based on experimental
findings and implementation requirements.