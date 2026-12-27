# Functional Test Report — v0.1.0

## 1. Test Objective

Verify the basic functionality of the wireless communication
system implemented on two BBC micro:bit V1 development boards.

The tests evaluate firmware initialization, user input handling,
radio transmission, message reception and system behaviour
when the receiving node is unavailable.

## 2. Test Environment

| Parameter | Value |
|-----------|-------|
| Firmware version | v0.1.0 development |
| Hardware | 2 × BBC micro:bit V1 |
| Programming language | MicroPython |
| Power supply | USB |
| Test environment | Indoor, unobstructed, bed surface |
| Distance between nodes | Approximately 60 cm |
| Test date | 2026-12-27 |

## 3. Radio Configuration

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
| Acknowledgement | Disabled |
| Automatic retransmission | Disabled |

## 4. Test Cases

| ID | Test | Expected Result | Actual Result | Status |
|----|------|-----------------|---------------|--------|
| TC-01 | System startup | Both nodes display "-" | Both nodes displayed "-" | PASS |
| TC-02 | Transmission A to B | Successful reception | 10/10 received | PASS |
| TC-03 | Transmission B to A | Successful reception | 10/10 received | PASS |
| TC-04 | Local display reset | Selected node displays "-" | Local reset successful | PASS |
| TC-05 | Receiver disconnected | Transmitter displays S | Transmitter displayed S | PASS |
| TC-06 | Receiver reconnected | No previous message received | No delayed delivery observed | PASS |
| TC-07 | Communication after reconnection | New message received | Communication restored | PASS |

## 5. Experimental Results

Both nodes were positioned approximately 60 cm apart on a
bed surface in an indoor environment without physical
obstructions between them.

Ten individual messages were transmitted in each direction.
Successful reception was verified manually using the LED
matrix of the receiving node.

### 5.1 Communication Performance

| Metric | A to B | B to A | Total |
|--------|--------|--------|-------|
| Packets transmitted | 10 | 10 | 20 |
| Packets received | 10 | 10 | 20 |
| Packets lost | 0 | 0 | 0 |
| Packet delivery ratio | 100% | 100% | 100% |
| Packet loss ratio | 0% | 0% | 0% |

### 5.2 Performance Metrics

Packet Delivery Ratio (PDR):

PDR = (Packets Received / Packets Transmitted) × 100%

Packet Loss Ratio (PLR):

PLR = (Packets Lost / Packets Transmitted) × 100%

### 5.3 Observations

- All 20 transmitted messages were successfully received
  during the bidirectional communication tests.
- Transmission was possible while the receiving node
  was powered off.
- Messages transmitted during receiver unavailability
  were not delivered after reconnection.
- Communication resumed successfully following reconnection
  without requiring a transmitter restart.

### 5.4 Hardware Demonstration

The following photographs demonstrate the operating states
of the two physical micro:bit V1 nodes running identical
firmware.

- Node A — Yellow board, black USB cable.
- Node B — Pink board, white USB cable.

The boards were positioned closer together for photographic
documentation. The communication performance tests were
conducted at approximately 60 cm.

#### Idle State

![Idle state](images/v0.1.0/idle-state.jpg)

Both nodes are initialized and ready to transmit
or receive messages.

#### Transmission from Node A to Node B

![A to B](images/v0.1.0/transmission-a-b.jpg)

Node A displays S, indicating transmission.
Node B displays R, indicating reception.

#### Transmission from Node B to Node A

![B to A](images/v0.1.0/transmission-b-a.jpg)

The communication direction is reversed without
modifying or reprogramming either node.

#### Video Demonstration

[View bidirectional communication demonstration](videos/v0.1.0/radio-demo.mp4)  

## 6. Known Limitations

### 6.1 Protocol Limitations

- No acknowledgement mechanism.
- No delivery confirmation at the transmitting node.
- No automatic retransmission.
- No packet sequence numbering.
- No sender identification.
- No duplicate packet detection.

### 6.2 Experimental Limitations

- Limited sample size of 20 transmission attempts.
- Manual verification of packet reception.
- Single transmission distance.
- Single transmission power configuration.
- No controlled interference testing.
- No latency or signal strength measurements.

## 7. Conclusion

All seven functional test cases passed under the specified
experimental conditions.

The implementation demonstrated successful bidirectional
wireless communication between two BBC micro:bit V1 nodes,
with no observed packet loss across 20 transmission attempts.

Testing with an unavailable receiver demonstrated that the
current implementation cannot confirm successful delivery.

The results establish a functional baseline for subsequent
development and performance evaluation.

## 8. Proposed Improvements

- Implement an acknowledgement mechanism.
- Introduce reception timeouts.
- Implement packet sequence numbering.
- Measure round-trip communication latency.
- Automate packet transmission and reception counting.
- Evaluate communication performance at different distances
  and transmission power levels.