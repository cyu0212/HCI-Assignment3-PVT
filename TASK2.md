# Task 2. Design & Prototype: A PVT-Based Game or Interactive System

[← Task 1](TASK1.md) · [Back to overview](README.md)

## Task 2.1. Concept and Design Rationale

**Prototype link:** https://claude.ai/artifact/TsBkskVMWkYXrTVtxWs9tE (source: [`prototype/index.html`](prototype/index.html))

### Design rationale

The First Class After Lunch is a browser-based auditory PVT: the participant is dozing in class, and the teacher's cough is the stimulus. It turns the PVT into a familiar scene, since the first class after lunch is when alertness dips. The participant's eyes are nearly closed, so the screen stays dim and blurred, and the only stimulus is the teacher's double cough. It plays after a random interval of 1–3 s, inside the steady noise of rain falling outside the classroom.

Detecting the cough relies on selective attention, the cocktail-party effect: the participant must pick the cough out of the noise. Sound is used as the stimulus because a dozing student's eyes are almost closed, and hearing is also faster: about 150 ms against 200 ms for vision.

Engagement comes from the story and the consequences of each response, not from extra tasks. The teacher turns around and the scene sharpens only after a response, so the visuals never cue the stimulus. The task stays a simple reaction: one stimulus, one key, so there is no Hick–Hyman choice cost and no Fitts's-law movement time. Responses under 100 ms count as false starts, because even the fastest Model Human Processor cycle (Tp + Tc + Tm ≈ 105 ms) cannot produce them. The onset is timed on the audio clock at the speaker, the cough level is fixed so the signal-to-noise ratio stays constant, and the session ends with the seven PVT metrics.

## Task 2.2. How the Prototype Keeps PVT Validity

Every game element sits around the PVT core, and none of it changes the timing or the response.

| Requirement | Implementation |
| --- | --- |
| Random inter-stimulus interval | After a fixed 1 s feedback period (1.6 s after a lapse), a uniform random wait of 1–3 s, so the cough onset cannot be predicted |
| Precise RT logging | The cough is scheduled on the Web Audio clock, and its onset is mapped to the page clock with `getOutputTimestamp()`, so output latency is included. RT = key-press timestamp − stimulus onset, in ms, at 0.1 ms resolution |
| False starts | A press before the cough, or RT < 100 ms; the scheduled cough is cancelled and the press is logged |
| Lapses | RT ≥ 500 ms; no response within 10 s is logged as a lapse with RT = 10,000 ms |
| Constant stimulus | The same two-cough recording, trimmed so its onset is the first audible sample; fixed level and position (front centre), so the signal-to-noise ratio never changes within a session |
| Background independent of trials | The rain plays continuously and never signals the onset |
| No visual cue | The drowsy view stays the same while waiting; the teacher turns around only after a response, as feedback |
| Single response | Space bar only: a simple reaction time with no pointing movement |
| Session length and feedback | 180 s; a school bell ends the class, and a report card shows the trial counts, the seven PVT metrics and RT over time, with CSV export |

## Task 2.3. Prototype Screenshots and Demo Video

**Demo video (30 s, public link):** https://drive.google.com/file/d/1BGndqSUn1jK0a983sieNP6npv8X_XNQo/view?usp=drive_link

The video shows the random delay before each cough, the participant's space-bar responses and the final report card. The participant playing the prototype is shown in Figure 3; Figures 4–7 follow one session in order: the start screen, the drowsy waiting view, the feedback after a response, and the report card at the bell.

<img src="screenshots/task2_participant.jpg" width="480" alt="The participant playing the prototype">

*Figure 3. The participant playing the prototype.*

<img src="screenshots/start_screen.jpg" width="600" alt="Start screen">

*Figure 4. Start screen: the story, the cocktail-party concept, the three rules and the fixed session settings.*

<img src="screenshots/waiting_view.jpg" width="600" alt="Drowsy waiting view">

*Figure 5. Waiting for the cough: half-closed eyelids, a dim and blurred classroom, and the teacher writing on the board with her back to the class. Nothing on screen changes when the two coughs play.*

<img src="screenshots/feedback.jpg" width="600" alt="Feedback after a response">

*Figure 6. Feedback after a response: the view sharpens, the teacher turns around, and the RT and the preceding random interval are shown.*

<img src="screenshots/report_card.jpg" width="460" alt="Report card">

*Figure 7. Report card after the school bell: trial counts, the seven PVT metrics with definitions, the RT of every trial, and CSV export.*

## Task 2.4. Results of a 3-Minute Test Session

In a 181 s session, the participant responded to 50 of 53 coughs within 100–499 ms, with 2 lapses and 1 false start; the median RT was 327.2 ms. The interval before each cough ranged from 1.07 to 2.96 s (mean 2.01 s), confirming that the ISI was random.

**Participant:** 22 years old, female, normal vision and hearing

| Trial statistic | Count |
| --- | :---: |
| Total trials | 53 |
| Valid trials (100–499 ms) | 50 |
| False starts (1 premature press, trial 45) | 1 |
| Lapses (trials 1 and 16: 731.7 and 568.2 ms) | 2 |

| PVT metric | Value |
| --- | :---: |
| 1/RT | 2.96 s⁻¹ |
| 1/RT500 | 3.02 s⁻¹ |
| 1/RT variability (P90 − P10) | 0.75 s⁻¹ |
| False RT | 1.9% (1 of 52 responses) |
| Lapses | 2 (3.8% of responses) |
| Fastest 10% (5 responses) | 3.42 s⁻¹ |
| Slowest 10% (5 responses) | 2.03 s⁻¹ |

<img src="screenshots/task2_rt_by_trial.png" width="720" alt="Reaction time of every trial">

*Figure 8. Reaction time of every trial in the session (data: [`data/task2_session_trials.csv`](data/task2_session_trials.csv)).*

### Summary

- **Values verified:** the in-game report card matches an independent calculation with [`pvt_analysis.py`](analysis/pvt_analysis.py).
- **Responses got faster:** splitting the 52 responses into halves, mean 1/RT rose from 2.82 s⁻¹ in the first half to 3.10 s⁻¹ in the second, about 10% faster.
- **Lapses came early:** the first lapse was on trial 1 (731.7 ms) and the second on trial 16 (568.2 ms); the remaining 37 trials had none.
- **Practice outweighed fatigue:** a PVT usually shows slower responses as the session goes on, but this session showed the opposite. Within 3 minutes the participant grew familiar with the cough and the rhythm of the game, and this gain outweighed any fatigue, consistent with the power law of practice.

---

[← Task 1](TASK1.md) · [Back to overview](README.md)
