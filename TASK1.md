# Task 1. Baseline Experience: Brief Psychomotor Vigilance Test (PVT-B)

[← Back to overview](README.md) · [Task 2 →](TASK2.md)

## Task 1.1. Running the Experiment

A friend completed the 3-minute Brief Psychomotor Vigilance Test (pvtb) from the PsyToolkit experiment library, run on the European server.

- I explained the task to the participant: watch the screen and press the key as soon as the counter starts, without pressing early. The participant gave verbal consent before starting.
- The participant sat comfortably in front of the screen in a quiet room and completed the full 3-minute session.

**Participant:** 22 years old, female, normal vision and hearing

<img src="screenshots/task1_participant.jpg" width="520" alt="The participant performing the PVT-B">

*Figure 1. The participant performing the PVT-B.*

**Video of the session:** https://drive.google.com/file/d/1K6xK7rwxoDMLKM6qhwL-EsgdiebC9Xn6/view?usp=drive_link

<img src="screenshots/task1_psytoolkit_summary.png" width="600" alt="PsyToolkit summary screen">

*Figure 2. PsyToolkit summary at the end of the session.*

**Raw data file:** [`data/pvtb.data.2026-115034578.txt`](data/pvtb.data.2026-115034578.txt) (also on [Google Drive](https://drive.google.com/file/d/1_0IjMbD-HYbSIfgwupCcM_hGP9xPHjEt/view?usp=drive_link))

## Task 1.2. Data Analysis

Across 64 completed trials, the participant made 55 valid responses, 5 lapses and 4 false starts. The mean RT on correct trials was 250.2 ms, matching the 250 ms shown on the PsyToolkit summary screen.

The metrics were computed with the Python script [`analysis/pvt_analysis.py`](analysis/pvt_analysis.py) from the raw PsyToolkit file:

```
python analysis/pvt_analysis.py data/pvtb.data.2026-115034578.txt
```

Scoring rules follow the assignment handout and Lecture 6:

- **False start:** a press before the counter starts, or RT < 100 ms.
- **Lapse:** RT ≥ 500 ms.
- **Valid trial:** 100 ms ≤ RT < 500 ms.
- **Responses:** all trials with RT ≥ 100 ms, lapses included. RTs are converted to 1/RT in s⁻¹.

### Basic trial statistics

| Measure | Value |
| --- | :---: |
| Total trials | 64 |
| Valid trials (100–499 ms) | 55 |
| Error trials: false starts (pressed before the counter: trials 20, 29, 38, 56) | 4 |
| Error trials: lapses (RT ≥ 500 ms: trials 28, 31, 33, 34, 49) | 5 |

### Performance summary: the seven PVT metrics

| Metric | Definition | Value |
| --- | --- | :---: |
| 1/RT | Mean reciprocal RT of all responses | 3.90 s⁻¹ |
| 1/RT500 | Mean reciprocal RT excluding lapses | 4.15 s⁻¹ |
| 1/RT variability | 90th minus 10th percentile of reciprocal RTs | 2.78 s⁻¹ |
| False RT | False starts ÷ responses | 6.7% (4 of 60) |
| Lapses | Number (and share of responses) with RT ≥ 500 ms | 5 (8.3%) |
| Fastest 10% | Mean reciprocal RT of the fastest 10% of responses | 5.09 s⁻¹ (6 responses) |
| Slowest 10% | Mean reciprocal RT of the slowest 10% of responses | 1.27 s⁻¹ (6 responses) |

- **Median RT:** 235.0 ms; correct-trial RTs ranged from 194 to 495 ms.
- **Lapses clustered mid-session:** 4 of the 5 lapses fell between trials 28 and 34 (about 1:16 to 1:32 into the test), showing a clear period of inattention.
- **Effect on the metrics:** these lapses (616–1039 ms) pull the Slowest 10% down to 1.27 s⁻¹ and widen the 1/RT variability to 2.78 s⁻¹.

---

[← Back to overview](README.md) · [Task 2 →](TASK2.md)
