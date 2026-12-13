# F1 True Pace Calculator

A standalone Python learning project developed by Kaden during the APEX Race Strategy Lab preparation (9–12 December 2026).

The calculator estimates a selected lap's hypothetical zero-fuel lap time from recorded lap time, starting and ending fuel mass, total race laps and selected lap number. It is a simple deterministic model, not a calibrated F1 performance model or a race-strategy optimiser.

## Development progress

- Derived the initial mathematical expression by hand.
- Isolated and corrected an erroneous multiplication by the selected lap number.
- Added numeric conversion, exception handling and range checks.
- Refactored input collection and calculation into functions using a dictionary.
- Added repeated calculations, a list of dictionary records, sequential numbering and separate-line history output.

The development appendix contains selected original screenshots, handwritten working and student annotations, with AI-assisted compilation and captions.

## Run

```bash
python3 TruePaceF1Calc.py
```

Enter Y to start, then the five requested inputs. Enter y to calculate again or n to exit. History lasts only for the current process. No third-party packages are required.

## Model

With recorded lap time t, initial and ending fuel masses m_start and m_end, N total laps and selected lap n, the implemented estimate is:

```text
fuel_at_lap_start = m_start - ((m_start - m_end) / N) * (n - 1)
corrected_pace = t - 0.035 * fuel_at_lap_start
```

The fuel burn per lap and sensitivity are assumed constant. The coefficient is a learning assumption, not an independently calibrated parameter. Tyre degradation, traffic, weather and uncertainty are not modelled.

## Test results

| Suite | Pass |
|---|---:|
| Original regression cases | 8/8 |
| Additional edge cases | 8/12 |
| Combined validation cases | 16/20 |
| Separate session history checks | 8/8 |

The additional failures are documented rather than concealed. See [TEST_RESULTS.md](TEST_RESULTS.md) and [Development appendix](docs/True_Pace_F1_Development_Appendix.docx).

## Skills demonstrated

Python numeric input, arithmetic, Boolean conditions, exception handling, functions, dictionaries, lists, loops, iterative debugging and test-based evaluation.

## Authorship

The submitted Python source is unchanged from the student's Google Drive file. Documentation, test execution and evidence selection were AI-assisted. The appendix preserves original student evidence and identifies editorial explanations. No generated implementation code is included. This is separate from the wider [APEX project](https://github.com/kadenm1/apex-race-strategy-lab).
