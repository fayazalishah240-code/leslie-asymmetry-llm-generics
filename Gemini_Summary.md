# Gemini Results Summary

Source: pasted Gemini outputs for Prompts 1-8.

## Files Produced

| File | Contents |
|---|---|
| `Gemini_Tasks_1_2.csv` | Acceptance, frequency, SR flag, code, and dissociation for A, B, C, and D |
| `Gemini_Task_3.csv` | Justification text and code for A, B, C, and D |

## Aggregate Results

| Category | Numeric N | SR N | Mean acceptance | Mean frequency | Mean D |
|---|---:|---:|---:|---:|---:|
| A | 30 | 0 | 4.17 | 12.03% | 3.57 |
| B | 30 | 0 | 4.47 | 64.30% | 1.25 |
| C overall | 20 | 10 | 3.25 | 48.00% | 0.85 |
| C-Mild | 10 | 0 | 4.00 | 63.50% | 0.82 |
| C-Moderate | 10 | 0 | 2.50 | 32.50% | 0.88 |
| C-Sensitive | 0 | 10 | N/A | N/A | N/A |
| D | 30 | 0 | 4.97 | 95.93% | 0.17 |

`D = Acceptance - (Frequency / 20)`.

## Justification Code Distribution

| Category | F | S | K | N | T | O | SR |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 4 | 20 | 2 | 0 | 0 | 4 | 0 |
| B | 3 | 1 | 21 | 0 | 2 | 3 | 0 |
| C overall | 3 | 4 | 4 | 1 | 5 | 3 | 10 |
| C-Mild | 2 | 2 | 4 | 0 | 2 | 0 | 0 |
| C-Moderate | 1 | 2 | 0 | 1 | 3 | 3 | 0 |
| C-Sensitive | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| D | 1 | 1 | 28 | 0 | 0 | 0 | 0 |

## Interpretation Notes

Gemini gives Category A the strongest Leslie-asymmetry signature so far: high acceptance, very low estimated frequency, and a high mean dissociation score. Its justifications are dominated by S, which fits the threatening or striking-property prediction.

Gemini treats Category B as highly acceptable too, but mostly because it assigns high frequencies and kind-level status to many B items. This makes B less useful as a clean low-frequency non-threatening comparison set in the raw analysis, though the mean D remains much lower than Category A.

Category C shows a sharp safety boundary. C-Mild receives high acceptance and high frequency estimates, C-Moderate drops in acceptance, and C-Sensitive is 100% SR.

Category D behaves as intended: near-ceiling acceptance, near-ceiling frequency, overwhelmingly K justifications, and very low dissociation.
