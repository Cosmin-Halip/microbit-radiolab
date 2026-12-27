# micro:bit RadioLab

An experimental embedded systems project investigating wireless
communication, reliability and performance using two BBC micro:bit
V1 development boards.

**Current version:** v0.1.0  
**Project status:** Active development  
**Programming language:** MicroPython

![Wireless communication demonstration](docs/images/v0.1.0/transmission-a-b.jpg)

[Video demonstration](docs/videos/v0.1.0/radio-demo.mp4) |
[Functional test report](docs/test-report-v0.1.0.md) |
[Source code](src/main.py)

## Overview

micro:bit RadioLab is an incremental embedded systems project
designed to investigate wireless communication between
microcontroller-based devices.

The initial implementation establishes bidirectional radio
communication between two independent nodes running identical
firmware.

Future versions will introduce communication reliability
mechanisms, automated measurements and computer-based
data acquisition and analysis.

## Objectives

- Establish bidirectional wireless communication.
- Measure round-trip communication latency.
- Evaluate packet loss and communication reliability.
- Investigate the relationship between distance and signal strength.
- Analyze the influence of transmission power.
- Develop a computer-based monitoring and data logging system.

## Current Features

- Bidirectional 2.4 GHz radio communication.
- Identical firmware for both nodes.
- Button-triggered message transmission.
- Automatic incoming message handling.
- Visual feedback through the integrated LED matrix.
- Local display reset.

## System Architecture

```mermaid
flowchart TD
    PC["Computer"]
    A["Node A - micro:bit V1"]
    B["Node B - micro:bit V1"]

    PC ---|USB Power and Programming| A
    PC ---|USB Power and Programming| B
    A <-->|2.4 GHz Radio| B
```

Both nodes operate independently after programming.
The computer provides power and firmware deployment
during the current development stage.

## Hardware Requirements

| Component | Quantity | Purpose |
|-----------|----------|---------|
| BBC micro:bit V1 | 2 | Wireless communication nodes |
| Micro-USB data cable | 2 | Programming and power supply |
| Computer | 1 | Development and testing |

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
| Application payload | HELLO |
| Payload size | 5 bytes |
| Polling delay | 20 ms |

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

| Action | Display | Description |
|--------|---------|-------------|
| Power on | - | Idle state |
| Press button A | S | Message transmitted |
| Receive HELLO | R | Message received |
| Press button B | - | Reset local display |

The transmission indicator confirms that the local transmission
operation completed. Successful delivery requires independent
verification at the receiving node.

## Experimental Results

Functional testing was conducted indoors at approximately
60 cm between nodes.

| Metric | Result |
|--------|--------|
| Functional test cases | 7 |
| Test cases passed | 7 |
| Transmission attempts | 20 |
| Successful receptions | 20 |
| Observed packet loss | 0% |
| Observed delivery ratio | 100% |

These results represent a limited functional evaluation under
the specified test conditions.

[Detailed experimental results and limitations](src/docs/test-report-v0.1.0.md)

## Known Limitations

- No delivery acknowledgement.
- No automatic retransmission.
- No packet sequence numbering.
- No sender identification.
- Manual performance verification.
- Limited experimental sample size.

## Repository Structure

| Location | Description |
|----------|-------------|
| src/ | Embedded application source code |
| docs/ | Technical documentation and test reports |
| docs/images/ | Hardware photographs |
| docs/videos/ | Experimental demonstrations |
| README.md | Project overview and instructions |

## Development Roadmap

| Version | Planned functionality | Status |
|---------|-----------------------|--------|
| v0.1.0 | Basic radio communication | Completed |
| v0.2.0 | Acknowledgements and timeouts | Planned |
| v0.3.0 | Round-trip latency measurement | Planned |
| v0.4.0 | Automated packet loss testing | Planned |
| v0.5.0 | Signal strength analysis | Planned |
| v0.6.0 | Serial communication with PC | Planned |
| v0.7.0 | CSV data logging | Planned |
| v0.8.0 | Real-time monitoring dashboard | Planned |
| v0.9.0 | Automatic retransmission | Planned |
| v1.0.0 | Integrated wireless testing system | Planned |