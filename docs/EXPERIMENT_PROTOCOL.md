# Experiment protocol

## Purpose

Measure stock and experimental autofocus performance in a way that separates focus acquisition speed from tracking reliability.

## Required record for every run

- Camera model and firmware version
- Lens model, firmware (if known), focal length, aperture
- AF-S or AF-C; focus area; AF priority settings
- Subject type, motion path, distance, and contrast
- Lighting level and colour temperature (if known)
- Battery level and camera temperature / warm-up state
- Number of trials and failures
- Raw timings and notes; do not retain only averages

## Suggested initial tests

1. **AF-S acquisition:** repeat focus from near-to-far and far-to-near on a high-contrast target.
2. **Low-contrast acquisition:** same protocol with controlled lower contrast.
3. **AF-C static-to-motion transition:** subject begins stationary and then moves predictably.
4. **AF-C direction reversal:** subject moves toward and away from camera.
5. **Reacquisition:** temporarily occlude the subject, then measure recovery.
6. **Burst tracking:** compare focus consistency across a short continuous-shooting sequence.

Use a tripod and a repeatable target where possible. Record at least 20 trials per condition before drawing conclusions.

## Metrics

- Acquisition time: half-press to confirmed focus (define confirmation method consistently).
- Tracking error: proportion of frames judged acceptably in focus using a predefined criterion.
- Reacquisition time: subject reappears to confirmed focus.
- Hunting incidence: number of unnecessary reversals / visible focus oscillations.
- Failure rate: trials that do not achieve focus within the defined timeout.

Report median, interquartile range, sample size, and failure count. Compare stock and experimental builds under matched conditions.

## Safety

Initial tests are observation-only. Do not write to camera firmware, NVRAM, calibration, or actuator-control settings as part of this protocol.
