# Capture and motion metrics

## Contents

1. Capture matrix
2. Browser recording
3. Analyzer requirements
4. Analyzer usage
5. Metric interpretation
6. Limitations

## 1. Capture matrix

Capture the smallest matrix that proves the requested claim:

| Artifact | Default duration | Purpose |
| --- | ---: | --- |
| Main loop | 12–20 s | Establish progression, rhythm, and stable motion hierarchy |
| Critical action ×3 | 5–10 s | Check responsiveness, repeatability, anticipation, impact, and recovery |
| Dense state | 5–10 s | Check readability, frame pacing, particles, and occlusion |
| Small viewport | 8–12 s | Check scaling, clipping, safe areas, and touch layout |
| Reference match | Same as target | Compare equivalent sequence, viewport, and duration |

Record capture metadata beside the artifacts:

```json
{
  "build": "branch or commit",
  "url": "http://127.0.0.1:3000",
  "viewport": {"width": 1280, "height": 720},
  "device_scale_factor": 1,
  "input_sequence": ["ArrowLeft 1s", "ArrowRight 1s", "Space x3"],
  "duration_seconds": 15,
  "notes": ["procedural obstacles; seed unavailable"]
}
```

Use the same conditions for target and reference when claiming fidelity. If equivalence is impossible, document the mismatch and downgrade confidence.

### User-supplied short recordings

A supplied clip shorter than the default matrix is still usable for a narrow diagnosis. Analyze only what the frames establish and list missing duration, route, input timing, build identity, camera settings, or reference equivalence under `limitations`.

Do not require the user to recreate evidence merely to answer a narrow question such as “does this two-second clip visibly move forward?” Do require the full matrix before issuing full visual signoff or making claims about responsiveness, long-term rhythm, repetition, failure states, or cross-viewport behavior.

## 2. Browser recording

Use an existing browser-control capability when available. Microsoft Playwright CLI supports explicit recording:

```bash
playwright-cli open http://127.0.0.1:3000 --headed
playwright-cli resize 1280 720
playwright-cli video-start target.webm
playwright-cli press ArrowRight
playwright-cli press Space
playwright-cli video-stop
playwright-cli close
```

Adapt input commands to the real game. Run the normal player path; JavaScript state mutation does not count as signoff input.

Do not install Playwright CLI automatically. If it is missing, use the environment's existing browser controller or ask before installing software.

### Playback fallback

When normal-speed video playback is unavailable:

- for clips up to five seconds, inspect every decoded frame;
- for longer clips, inspect a full-duration contact sheet and dense consecutive frames around critical actions;
- record that real-time playback was unavailable;
- leave audio, real-time pacing, rhythm, input latency, and responsiveness scores `null` unless other synchronized evidence proves them;
- do not use the fallback for full signoff.

## 3. Analyzer requirements

`scripts/analyze_motion.py` requires Python 3 plus FFmpeg/ffprobe for its portable fallback:

```bash
ffmpeg -version
ffprobe -version
```

When NumPy and OpenCV are already available, the default `auto` backend adds optical-flow magnitude and direction metrics. Check with:

```bash
python3 -c 'import cv2, numpy; print(cv2.__version__)'
```

The FFmpeg fallback reports regional frame-difference energy and leaves optical-flow fields as `null`. If neither backend is available, install only with authorization or omit numeric motion analysis and state the limitation. Visual review still remains required.

The analyzer resizes frames to a bounded working width and samples frames at a configurable rate. It does not modify the source video.

## 4. Analyzer usage

Basic analysis:

```bash
python3 scripts/analyze_motion.py target.webm --output target-motion.json
```

Reference comparison:

```bash
python3 scripts/analyze_motion.py target.webm \
  --reference reference.webm \
  --output comparison-motion.json
```

Exclude a camera-relative avatar occupying the center-bottom region:

```bash
python3 scripts/analyze_motion.py target.webm \
  --exclude-center 0.35,0.35,0.65,0.85 \
  --output target-motion.json
```

Coordinates are normalized `x1,y1,x2,y2`. The exclusion applies to every depth band, so keep it as tight as practical.

Useful options:

```text
--sample-fps 12       target analysis sample rate
--max-width 640       resize width used for analysis
--max-pairs 360       maximum sampled frame pairs
--active-threshold 0.5  optical-flow magnitude considered active
--backend auto        prefer OpenCV, otherwise use FFmpeg frame differences
--pretty              print indented JSON to stdout
```

## 5. Metric interpretation

The JSON reports per-video metrics and, when requested, target/reference ratios.

- `temporal_motion_coverage`: fraction of sampled frame pairs with non-trivial pixel change.
- `static_pair_rate`: fraction of sampled pairs with very little change.
- `flow_p75_px`: median across sampled pairs of the regional 75th-percentile flow magnitude; `null` with the FFmpeg fallback.
- `active_flow_ratio`: fraction of analyzed pixels above the flow activity threshold.
- `direction_coherence`: net flow vector magnitude divided by average flow magnitude. Near zero means motion directions cancel; near one means a shared direction dominates.
- `mean_dx_px`, `mean_dy_px`: average active-flow direction in image coordinates.
- `bottom_to_middle_flow_ratio`: near-field motion proxy.
- `middle_to_top_flow_ratio`: mid-to-far motion proxy.
- `bottom_to_middle_motion_ratio` and `middle_to_top_motion_ratio`: regional frame-difference depth proxies available with either backend.
- `target_to_reference.*`: ratios for a small set of comparable motion statistics.

A comparison ratio is `null` when its reference denominator is zero or when the selected backend does not report the underlying metric. Read the per-video values directly; the analyzer emits a comparison warning instead of treating an undefined ratio as equivalence.

For forward travel, bottom flow often exceeds middle flow and middle flow often exceeds top flow. This is a cue, not a universal law: slopes, camera pitch, screen shake, orthographic art, and scene composition can change the pattern.

Treat ratios between `0.8` and `1.25` as broadly similar only when capture conditions match and visual inspection agrees. Do not use this interval as an automatic pass threshold across unrelated games.

## 6. Limitations

- Dense particles and procedural snow can dominate optical flow. Exclude or separately capture them when possible.
- The analyzer does not identify semantic objects or distinguish camera motion from object motion.
- Frame interpolation, browser capture cadence, compression, and dropped frames affect results.
- A high motion score can still feel wrong because motion lacks depth, progression, readability, or player control.
- A low top-band score can be correct for a distant sky; judge the whole cue hierarchy.
- Reference ratios are invalid when duration, input, camera, viewport, or crop differ substantially.
