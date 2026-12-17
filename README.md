# SWYNEX Internship — Task 2: Simulate Firmware

## Purpose
A Python simulation of a fictional sensor monitor using the supplied 24-row practice dataset.

## Files
- `firmware_simulator.py` — simulator source.
- `practice-data.csv` — supplied synthetic input copy.
- `simulator-output.csv` — generated results.
- `validation-evidence.csv` — expected and observed test outcomes.
- `execution-log.txt` — actual run summary.
- `IMPLEMENTATION-REPORT.md` — decisions, assumptions and limitations.

## Firmware flow
Read a row → validate fields → compare value with threshold → set firmware state → record transition → write output CSV.

Rule: `value > threshold` produces `ALERT`; otherwise the state is `NORMAL`. The original `status` field is preserved and not confused with the firmware alarm state.

## Run
Requires Python 3.9+; no external packages.
```bash
python firmware_simulator.py
```
Optional paths:
```bash
python firmware_simulator.py practice-data.csv simulator-output.csv
```

## Assumptions and limitations
All readings are fictional practice values. The supplied data dictionary does not define physical units, so no units are invented or converted. Equality to threshold is NORMAL. This is a software-only simulation; it does not connect to physical sensors or microcontrollers and is not safety-certified.
