# Test results — 13 December 2026

Fresh subprocess execution of the unchanged Drive file, SHA-256 `a20e17e99f4455fb64c092d8e9dfe6ae62100e79dbb9a1f179447cf3e834dcc5`. It matches the final submitted 12 December file byte-for-byte. Expected numeric outcomes were checked against the implemented linear fuel-correction model, not against actual F1 race data.

## Original eight regression cases

Inputs are raw lap time (s), starting fuel (kg), ending fuel (kg), total race laps, selected lap. Each run starts with y and supplies n after the calculation where applicable. Rejection means no pace returned, a validation message, exit code 0 and no stderr.

| ID | Description | Inputs | Expected | Observed | Result |
|---|---|---|---|---|---|
| T01 | First lap | 90,100,10,50,1 | 86.50 s | 86.50 s | Pass |
| T02 | Middle lap | 90,100,10,50,26 | 88.08 s | 88.08 s | Pass |
| T03 | Final lap | 90,100,10,50,50 | 89.59 s | 89.59 s | Pass |
| T04 | Nonnumeric time | abc,100,10,50,1 | Reject | Invalid data | Pass |
| T05 | Zero race laps | 90,100,10,0,1 | Reject | Lap count rejected | Pass |
| T06 | Lap beyond race | 90,100,10,50,51 | Reject | Selected lap exceeds total | Pass |
| T07 | Negative starting fuel | 90,-100,10,50,1 | Reject | Fuel rejected | Pass |
| T08 | Negative race laps | 90,100,10,-50,1 | Reject | Lap count rejected | Pass |

**8/8 passed.**

## Additional edge cases

| ID | Description | Inputs | Expected | Observed | Result |
|---|---|---|---|---|---|
| E01 | Zero ending fuel | 90,100,0,50,50 | 89.93 s | 89.93 s | Pass |
| E02 | Constant fuel | 90,100,100,50,25 | 86.50 s | 86.50 s | Pass |
| E03 | Empty raw time | empty,100,10,50,1 | Reject | Invalid data | Pass |
| E04 | Zero raw time | 0,100,10,50,1 | Reject | Lap time rejected | Pass |
| E05 | Negative ending fuel | 90,100,-10,50,1 | Reject | Fuel rejected | Pass |
| E06 | Zero selected lap | 90,100,10,50,0 | Reject | Selected lap rejected | Pass |
| E07 | Ending fuel exceeds starting fuel | 90,10,100,50,1 | Reject | 89.65 s | Fail |
| E08 | NaN raw time | nan,100,10,50,1 | Reject | nan s | Fail |
| E09 | Infinite starting fuel | 90,inf,10,50,1 | Reject | nan s | Fail |
| E10 | Fractional race laps | 90,100,10,50.5,1 | Reject | Invalid data | Pass |
| E11 | Zero starting fuel | 90,0,0,50,1 | Reject | Fuel rejected | Pass |
| E12 | Nonpositive corrected time | 1,100,10,50,1 | Reject | -2.50 s | Fail |

**8/12 passed; combined 16/20 (80%).** Constant fuel is accepted as a limiting case of the mathematical model; increasing fuel is invalid under its consumption-only assumption.

## Repeated-calculation session

Input sequence: Y; 90,100,10,50,1; y; 80,100,10,50,4; y; 92,100,10,50,26; N.

| Calculation | Raw lap time | Total laps | Selected lap | Observed corrected pace |
|---:|---:|---:|---:|---:|
| 1 | 90.0 | 50 | 1 | 86.50 s |
| 2 | 80.0 | 50 | 4 | 76.69 s |
| 3 | 92.0 | 50 | 26 | 90.08 s |

Eight checks passed: three repetitions; fresh inputs; expected results; dictionary records; earlier records retained; sequential IDs; separate display lines; graceful uppercase N exit. Exit code 0, stderr empty. Six displayed dictionary lines correspond to cumulative history lengths 1, 2 and 3.

## Development history and interpretation

The original learning appendix records an early AI-assisted review of 13/20, followed by a narrower 8/8 regression retest and a reported 8/8 history check. These are different test suites and historical reports, not a directly comparable progression or proof of complete validation. The results above are fresh executions of the final Drive source. See [the separate development appendix](docs/True_Pace_F1_Development_Appendix.docx) for student evidence.

Further improvements: reject nonfinite inputs, invalid fuel progression and nonpositive corrected time; improve error recovery; pass data explicitly into the calculator function; separate modules; retain numeric rather than formatted text values where useful. No fixes were applied to the student's source.

Testing and report preparation were AI-assisted.
