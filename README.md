# Human-Computer Interaction · Assignment 3 – Vigilance and PVT

**115034578 陳育柔**

This repository holds the full report and code for Assignment 3. The report is split into two pages:

| | Contents |
| --- | --- |
| **[Task 1. Baseline Experience: Brief Psychomotor Vigilance Test (PVT-B)](TASK1.md)** | Running the PsyToolkit PVT-B with a friend, the raw data, and the analysis: trial statistics and the seven PVT metrics |
| **[Task 2. Design & Prototype: A PVT-Based Game or Interactive System](TASK2.md)** | *The First Class After Lunch*, an auditory cocktail-party PVT: design rationale, PVT validity, screenshots, demo video, and the results of a 3-minute test session |

## Quick links

- **Play the prototype:** https://claude.ai/artifact/TsBkskVMWkYXrTVtxWs9tE
- **Demo video (30 s):** https://drive.google.com/file/d/1BGndqSUn1jK0a983sieNP6npv8X_XNQo/view?usp=drive_link
- **Task 1 session video:** https://drive.google.com/file/d/1K6xK7rwxoDMLKM6qhwL-EsgdiebC9Xn6/view?usp=drive_link

<img src="screenshots/feedback.jpg" width="640" alt="The First Class After Lunch: feedback after a response">

## Results at a glance

| | Task 1: PsyToolkit PVT-B | Task 2: The First Class After Lunch |
| --- | :---: | :---: |
| Trials | 64 | 53 |
| Valid / false starts / lapses | 55 / 4 / 5 | 50 / 1 / 2 |
| 1/RT (s⁻¹) | 3.90 | 2.96 |
| 1/RT500 (s⁻¹) | 4.15 | 3.02 |
| 1/RT variability (s⁻¹) | 2.78 | 0.75 |
| False RT | 6.7% | 1.9% |
| Lapses | 5 (8.3%) | 2 (3.8%) |
| Fastest 10% (s⁻¹) | 5.09 | 3.42 |
| Slowest 10% (s⁻¹) | 1.27 | 2.03 |

## How to run

**Prototype:** open [`prototype/index.html`](prototype/index.html) in Chrome or Edge (no installation or internet needed). Use wired headphones or speakers, keep the session at 180 s or longer, click **Start class**, and press **Space** whenever you hear the cough.

**Analysis** (Python 3; `matplotlib` only for `--plot`):

```
python analysis/pvt_analysis.py data/pvtb.data.2026-115034578.txt
python analysis/pvt_analysis.py data/task2_session_trials.csv --plot data/task2_rt_by_trial.png
```

## Repository structure

```
README.md      this overview
TASK1.md       Task 1 report
TASK2.md       Task 2 report
prototype/     index.html (the game), README.md, assets/ (teacher illustration, cough recording)
analysis/      pvt_analysis.py
data/          Task 1 PsyToolkit raw data and Task 2 session data, with script outputs
screenshots/   figures used in the reports
```
