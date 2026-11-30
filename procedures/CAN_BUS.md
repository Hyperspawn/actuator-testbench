# CAN bus health

robit-man's MCP2515 stability audit (Dropbear, `Control System/Low Level Control/MCP2515_STABILITY_AUDIT.md`,
2026-09-26) is the reference. In short:

- **Hardware:** the leg controllers run the motors' 1 Mbit/s bus on an MCP2515 with an 8 MHz clock. That gives a 1 TQ
  phase segment 2 where Microchip requires at least 2 TQ: it can appear to work and is not datasheet-compliant. **Use a
  16 MHz MCP2515 clock** (a different crystal or module) and keep 1 Mbit/s.
- **Firmware** `.54` owns one transmit mailbox, validates each transmit, runs all CAN I/O in one task, and drains the
  receive mailboxes one at a time. It is accepted for read-only observation only.
- **Live result (2026-09-26):** right leg 5 motors answering, left leg 4; after 16 / 7.7 minutes TEC/REC 0/73 and
  28/45; transient receive warnings and one error-counter breaker trip. It did not pass the five-minute motion
  readiness gate.

## The read-only acceptance gate (per leg, at least five minutes)

1. the expected firmware version and one-shot transmit;
2. no serial-record corruption during recovery;
3. no persistent TXREQ ownership and zero abort failures;
4. no growth in RX overflows after startup;
5. TEC/REC return to and stay near zero;
6. no repeated five-second recovery loop;
7. every motor that is present replies repeatably at its address;
8. missing addresses back off without starving the others;
9. no motion command is sent during the gate.

Passing it validates the software. Motion on the bus needs the 16 MHz clock (or an equivalent compliant timing) and
then this gate again.
