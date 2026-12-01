# The First Class After Lunch · A Cocktail-Party PVT

HCI Assignment 3 – Task 2 prototype.

You are dozing in the first class after lunch. Your eyes are nearly closed, the air conditioner hums and rain hits the window.
The only signal that matters is the teacher's **cough**: press **Space** as soon as you hear it.

## How to run
1. Open `index.html` in Chrome or Edge. No installation or internet is needed: the teacher illustration and the cough recording are embedded in the file. The background noise is synthesized with the Web Audio API.
2. Use **wired** headphones or speakers. Bluetooth adds roughly 100–300 ms of output latency, which would inflate every RT.
3. Optionally enter a participant ID, choose the noise level, keep the duration at **180 s or more**, then click "Start class".
4. Press `Space` when you hear the cough. Press `Esc` to end early.
5. When the bell rings, the report card shows the 7 PVT metrics. Click "Download raw data (CSV)" to save the trial data.

## PVT mechanics
| Item | Implementation |
|---|---|
| Stimulus | The teacher's two coughs (recorded sound, `assets/cough_two.wav`), fixed level and fixed position (front centre), so the SNR is constant. RT onset = the first audible sample of the first cough. |
| Visuals | Drowsy first-person view; the teacher writes on the board with her back to the class. She turns around (`assets/teacher_front.png`) only as feedback after your response, so the visual never cues the stimulus. |
| Background | Rain (left) and air conditioner with 60 Hz hum (right), random and independent of the trial schedule |
| ISI | Uniform random 1–3 s, after a fixed 1 s feedback period (1.6 s after a lapse) |
| Timing | The cough is scheduled on the audio clock (`AudioContext`). Its onset is mapped to `performance.now()` with `getOutputTimestamp()`, so output latency is included. RT = `keydown.timeStamp` − onset. |
| False start | Press before the cough (premature), or RT < 100 ms |
| Lapse | RT ≥ 500 ms; no response within 10 s is recorded as RT = 10000 ms |
| Response | Single key (Space): simple RT, no pointing movement |

## The 7 metrics (Lecture 6)
1/RT · 1/RT500 · 1/RT variability (P90 − P10 of 1/RT) · False RT % · Lapses · Fastest 10 % (mean 1/RT) · Slowest 10 % (mean 1/RT).
"Responses" are trials with RT ≥ 100 ms, lapses included. False RT % = false starts ÷ responses.

## CSV columns
`trial, status (valid | lapse | false_start | premature), rt_ms, isi_ms, onset_session_ms, press_ms (premature only: ms after the ISI started), timeout, timing`

## Custom cough sound (optional)
On the start screen, choose an audio file under "Custom cough sound". Leading silence is trimmed automatically, so the RT onset is the first audible sample.

## Files
- `index.html`: the complete, self-contained prototype (assets embedded)
- `assets/teacher_front.png`, `assets/cough_two.wav`: the same assets as separate files, for reference
