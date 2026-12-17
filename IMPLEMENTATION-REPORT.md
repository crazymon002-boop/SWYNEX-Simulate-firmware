# Task 2 — Implementation and Validation Report

## Objective
Implement simulated sensor reads and threshold state logic.

## Implementation
The program reads the six supplied CSV fields, checks required values, validates sensor names (voltage/current/temperature), source statuses (open/pending/closed), ISO-8601 timestamps and non-negative numeric readings/thresholds. It compares each reading against its threshold and records NORMAL or ALERT in a separate firmware state field.

## Output
`simulator-output.csv` preserves the six original fields and appends `threshold_exceeded`, `firmware_state`, and `state_transition`. `execution-log.txt` records the actual execution counts.

## Validation
`validation-evidence.csv` records normal, threshold-breach, empty-input and invalid-sensor cases, including expected and observed outcomes.

## Assumptions and limitations
The supplied readings are synthetic and the dictionary does not specify physical units. The simulation therefore does not infer units. It is not connected to real hardware, does not model sensor noise or calibration, and is not suitable for safety-critical control.

## Reproduction
Use Python 3.9 or later. No third-party libraries are needed. Run `python firmware_simulator.py` from this folder.
