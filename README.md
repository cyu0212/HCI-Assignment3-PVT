# The First Class After Lunch: A Cocktail-Party PVT

HCI Assignment 3 (Vigilance and PVT), National Tsing Hua University, Autumn 2026 · 115034578 陳育柔

An auditory Psychomotor Vigilance Test (PVT) disguised as a familiar scene: you are dozing in the first class after lunch, rain is falling outside, and the only thing that matters is the teacher's cough. Hear it in the noise, press **Space**, and sit up before she turns around.

**Live demo:** https://claude.ai/artifact/TsBkskVMWkYXrTVtxWs9tE

![Start screen](screenshots/start_screen.jpg)

| Waiting for the cough | After a response |
| --- | --- |
| ![Waiting view](screenshots/waiting_view.jpg) | ![Feedback](screenshots/feedback.jpg) |

## How to run
1. Open `prototype/index.html` in Chrome or Edge. No installation or internet needed; the teacher illustration and the cough recording are embedded.
2. Use **wired** headphones or speakers (Bluetooth adds roughly 100–300 ms of delay).
3. Keep the session at 180 s or longer, click **Start class**, and press **Space** whenever you hear the cough.
4. At the bell, the report card shows the seven PVT metrics; **Download raw data (CSV)** saves every trial.

## PVT design
| Requirement | Implementation |
| --- | --- |
| Random ISI | Uniform 1–3 s after a fixed 1 s feedback period |
| RT logging | Cough scheduled on the Web Audio clock; onset mapped with `getOutputTimestamp()`, so output latency is included |
| False start | Press before the cough, or RT < 100 ms |
| Lapse | RT ≥ 500 ms (no response within 10 s = 10,000 ms) |
| Constant stimulus | Same two-cough recording, fixed level and position, so the signal-to-noise ratio never changes |
| No visual cue | The scene changes only after a response |
| Feedback | Report card with trial counts, the seven PVT metrics (Lecture 6), RT over time, CSV export |

## Analysis script
`analysis/pvt_analysis.py` computes the trial statistics and the seven PVT metrics (1/RT, 1/RT500, 1/RT variability, False RT, Lapses, Fastest 10%, Slowest 10%) from either PsyToolkit PVT-B data or the prototype's CSV.

```
python analysis/pvt_analysis.py data/pvtb.data.2026-115034578.txt
python analysis/pvt_analysis.py data/task2_session_trials.csv --plot data/task2_rt_by_trial.png
```
Python 3; `matplotlib` only for `--plot`, `openpyxl` only for .xlsx input.

## Results
| | Task 1: PsyToolkit PVT-B | Task 2: this prototype |
| --- | --- | --- |
| Trials | 64 | 53 |
| Valid / false starts / lapses | 55 / 4 / 5 | 50 / 1 / 2 |
| 1/RT (s⁻¹) | 3.90 | 2.96 |
| 1/RT500 (s⁻¹) | 4.15 | 3.02 |
| 1/RT variability (s⁻¹) | 2.78 | 0.75 |
| False RT | 6.7% | 1.9% |
| Fastest 10% / Slowest 10% (s⁻¹) | 5.09 / 1.27 | 3.42 / 2.03 |

![RT by trial](screenshots/task2_rt_by_trial.png)

## Repository structure
```
prototype/    index.html (the game), README.md, assets/ (teacher illustration, cough recording)
analysis/     pvt_analysis.py
data/         Task 1 PsyToolkit raw data and Task 2 session data, with script outputs
screenshots/  images used in this README
```
