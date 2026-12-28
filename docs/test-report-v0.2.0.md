# Functional Test Report — v0.2.0

## 1. Overview

This report documents the functional validation of the
acknowledgement mechanism and timeout management introduced
in micro:bit RadioLab v0.2.0.

Testing was performed using two physical BBC micro:bit V1
development boards running identical MicroPython firmware.

## 2. Test Objectives

- Verify bidirectional message acknowledgement.
- Validate communication state transitions.
- Verify timeout detection when the receiving node is unavailable.
- Evaluate the handling of repeated transmission requests.
- Verify manual communication state reset.
- Investigate concurrent transmission requests.

## 3. Test Configuration

### 3.1 Hardware and Environment

| Parameter | Configuration |
|---|---|
| Development boards | 2 × BBC micro:bit V1 |
| Firmware version | v0.2.0 |
| Programming language | MicroPython |
| Power supply | Battery packs |
| Environment | Indoor, unobstructed |
| Verification method | Manual observation of LED matrices |

### 3.2 Firmware Configuration

| Parameter | Value |
|---|---|
| Radio group | 42 |
| Communication frequency band | 2.4 GHz |
| Acknowledgement timeout | 500 ms |
| Polling interval | 20 ms |
| Request payload | HELLO |
| Acknowledgement payload | ACK |
| Automatic retransmission | Disabled |

### 3.3 Communication States

| State | Description | LED indication |
|---|---|---|
| IDLE | Ready to initiate communication | - or R |
| WAIT_ACK | Waiting for acknowledgement | S |
| SUCCESS | Acknowledgement received | ✓ |
| TIMEOUT | Acknowledgement deadline expired | X |

The R indication represents message reception while the
node remains in the IDLE state.

## 4. Functional Test Cases and Results

### 4.1 Test Procedure

Each test was performed manually using two micro:bit V1
boards, designated Node A and Node B.

The LED matrices were used to observe communication states
and verify the expected firmware behaviour.

Unless otherwise specified, both nodes were placed in the
IDLE state before each test.

### 4.2 Functional Test Results

| Test ID | Test description | Expected behaviour | Result |
|---|---|---|---|
| TC-01 | System initialization | Both nodes display the idle indicator | PASS |
| TC-02 | Transmission from Node A to Node B | Node A displays ✓ and Node B displays R | PASS |
| TC-03 | Manual state reset | Both nodes return to IDLE after pressing button B on each board | PASS |
| TC-04 | Transmission from Node B to Node A | Node B displays ✓ and Node A displays R | PASS |
| TC-05 | Transmission with receiver powered off | Sender displays S followed by X | PASS |
| TC-06 | Repeated transmission requests during WAIT_ACK | Additional requests are ignored without restarting the timeout | PASS |
| TC-07 | Manual reset during WAIT_ACK | Pending transaction is cancelled and the node returns to IDLE | PASS |
| TC-08 | Transmission request during SUCCESS | New transmission request is ignored | PASS |
| TC-09 | Transmission request during TIMEOUT | New transmission request is ignored | PASS |
| TC-10 | Communication recovery after timeout | Successful communication is restored after receiver reconnection and manual reset | PASS |

### 4.3 Test Summary

| Metric | Result |
|---|---:|
| Total functional test cases | 10 |
| Passed | 10 |
| Failed | 0 |
| Functional test pass rate | 100% |

All ten functional test cases passed under the specified
experimental conditions.

Timeout behaviour was verified through visual observation.
The exact timeout duration was not independently measured.

The functional test pass rate does not represent a
statistical measurement of packet delivery reliability.

### 4.4 Hardware Validation Evidence

#### TC-02 — Transmission from Node A to Node B

![Successful acknowledgement from Node B](images/v0.2.0/ack-a-to-b.jpg)

*Figure 1 — Node A (left) displays successful acknowledgement
(✓), while Node B (right) displays the reception indicator (R).*

#### TC-04 — Transmission from Node B to Node A

![Successful acknowledgement from Node A](images/v0.2.0/ack-b-to-a.jpg)

*Figure 2 — Node B (right) displays successful acknowledgement
(✓), while Node A (left) displays the reception indicator (R).*

#### TC-05 — Communication Timeout

[Watch timeout demonstration](videos/v0.2.0/timeout-demo.mp4)

*Video 1 — The transmitting node enters the TIMEOUT state
when the receiving node is powered off and no acknowledgement
is received within the configured timeout period.*

## 5. Concurrent Transmission Experiment

### 5.1 Objective

Investigate the behaviour of the acknowledgement mechanism
when both communication nodes attempt to initiate a
transmission at approximately the same time.

### 5.2 Experimental Procedure

Both micro:bit boards were positioned side by side in close
proximity and powered using individual battery packs.

The following procedure was repeated 20 times:

1. Reset both nodes to the IDLE state.
2. Press button A on both nodes as simultaneously as possible.
3. Allow sufficient time for both transactions to complete.
4. Record the final LED indications.
5. Reset both nodes before the next attempt.

### 5.3 Experimental Results

**TC-11 — Concurrent Transmission Requests**

| Node A | Node B | Occurrences |
|---|---|---:|
| SUCCESS | SUCCESS | 20 |
| SUCCESS | TIMEOUT | 0 |
| TIMEOUT | SUCCESS | 0 |
| TIMEOUT | TIMEOUT | 0 |
| Other combinations | | 0 |
| **Total** | | **20** |

Both nodes reached the SUCCESS state in all 20 attempts.
No communication timeouts were observed during this experiment.

### 5.4 Experimental Evidence

[Watch concurrent transmission demonstration](videos/v0.2.0/simultaneous-transmission.mp4)

*Video 2 — Both nodes successfully complete their respective
communication transactions following approximately simultaneous
button presses.*

### 5.5 Observations and Interpretation

Frame-by-frame inspection of the recorded demonstration
revealed a brief intermediate reception indication (R)
on Node A before both nodes displayed successful
acknowledgement indicators.

The firmware permits incoming HELLO messages to be
acknowledged regardless of the current communication state.

However, the reception indicator is displayed only when
the receiving node is in the IDLE state.

This observation suggests that one node processed an incoming
message before initiating its own transmission.

Possible contributing factors include:

- Differences in manual button activation timing.
- Independent execution of the firmware on each board.
- Differences in polling loop execution timing.
- The configured 20 ms polling interval.

### 5.6 Experimental Limitations

Manual button activation does not guarantee simultaneous
radio transmission.

The exact transmission timestamps and packet arrival times
were not measured.

Consequently, these results cannot establish collision
immunity or guarantee successful communication under
precisely synchronised transmission conditions.

Further investigation would require controlled transmission
timing and automated data collection.

## 6. Known Limitations

### 6.1 Protocol Limitations

- No automatic retransmission following a timeout.
- No packet sequence numbering.
- No unique sender or receiver identification.
- No duplicate packet detection.
- No association between acknowledgements and individual requests.
- No collision avoidance mechanism.
- Only one pending outgoing transaction per node.
- Manual reset required before initiating another transaction
  following SUCCESS or TIMEOUT.

### 6.2 Timing Limitations

- Timeout detection depends on polling loop execution.
- Acknowledgements received near the timeout boundary may
  be rejected if processed after the deadline.
- The configured polling interval introduces processing delays.
- Round-trip communication latency is not measured.

### 6.3 Experimental Limitations

- Limited number of experimental repetitions.
- Manual activation of transmission requests.
- Visual verification of communication states.
- No automated data collection.
- No controlled interference testing.
- No systematic variation of transmission distance or power.
- No precise synchronisation between communication nodes.

## 7. Conclusions

Version 0.2.0 successfully introduces an application-level
acknowledgement mechanism and non-blocking timeout management
using a finite state machine.

All ten functional test cases passed under the specified
experimental conditions.

An additional concurrent transmission experiment produced
successful acknowledgement indications on both nodes in
20 out of 20 attempts.

The implemented firmware allows a node to acknowledge
incoming messages while waiting for acknowledgement of
its own transmission.

The experimental results demonstrate the expected functional
behaviour of the implemented communication mechanism within
the tested conditions.

Further development will focus on transaction identification,
communication performance measurements, automated testing
and improved communication reliability.