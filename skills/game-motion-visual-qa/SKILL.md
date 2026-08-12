---
name: game-motion-visual-qa
description: Independently capture, measure, and review runtime game motion and visual quality from a playable web build or gameplay recording. Use for Phaser, Canvas, WebGL, pixel-art, animation-heavy UI, endless-runner, platformer, racing, or similar work when Codex must judge game feel, forward-motion cues, parallax, responsiveness, animation quality, reference fidelity, visual polish, or final visual signoff instead of relying on the implementer's own impression.
---

# Game Motion Visual QA

Evaluate what a player actually sees and feels. Keep implementation and review separate, combine recordings with deterministic measurements, and fail closed when the evidence does not support the visual claim.

## Non-negotiable boundaries

- Review a playable build or a sufficiently detailed recording. Do not infer game feel from source code alone.
- Diagnose and verify. Do not edit the game unless the user separately asks for implementation.
- Treat functionality, static visual quality, motion quality, and reference fidelity as separate gates.
- Do not call a self-review independent. If a fresh subagent is unavailable, label the result `self_review` and withhold independent signoff.
- Do not let measurements overrule an obvious visual defect. Metrics support visual evidence; they do not replace it.
- Preserve uncertainty. Snow, particles, screen shake, cuts, and animated HUDs can inflate motion measurements.

## Choose the review mode

- **Motion diagnosis:** Explain why movement feels static, floaty, slow, disconnected, or unlike forward travel.
- **Reference comparison:** Compare a target recording with a reference recording under equivalent interaction and viewport conditions.
- **Full visual QA:** Review art cohesion, animation, readability, clipping, responsive layout, performance artifacts, and motion.
- **Final signoff:** Require an independent reviewer, complete evidence packet, valid report, and no blocking findings.

For detailed scoring and severity rules, read [references/rubric.md](references/rubric.md). For capture and measurement commands, read [references/capture-and-metrics.md](references/capture-and-metrics.md). For the reviewer packet and isolation rules, read [references/independent-review.md](references/independent-review.md).

## Workflow

### 1. Define observable claims

Translate subjective intent into observable checks before recording. Examples:

- “Feels like moving forward” becomes near-field expansion, continuous ground motion, depth-layer speed separation, obstacle approach, and camera-relative progression.
- “Jump feels responsive” becomes input-to-first-visible-response latency, anticipation length, apex readability, landing response, and recovery time.
- “Matches the reference” becomes equivalent route, input sequence, viewport, duration, key states, composition, motion hierarchy, and pacing.

Create a QA inventory containing:

- scope and target platform;
- target feel in one sentence;
- controls and critical interactions;
- visible claims to verify;
- reference artifacts, if any;
- required viewport and reduced-motion behavior;
- explicit exclusions.

Do not invent a reference target that the user did not provide.

### 2. Capture reproducible evidence

Use normal player input, not internal state mutation, for signoff. Record at least:

- one clean 12–20 second main-loop run;
- one critical interaction repeated three times;
- one densest or highest-motion state;
- one smaller supported viewport when responsive behavior matters;
- a matching reference clip when doing reference comparison.

Keep the target and reference capture conditions as equivalent as practical. Record the URL/build identifier, commit, viewport, device scale, input sequence, capture duration, and any known nondeterminism.

If the user supplies only a short clip, analyze it as-is for a narrowly stated claim. Missing duration, interaction timestamps, build identity, or reference equivalence are limitations for that diagnosis, but they prevent full signoff. Do not silently broaden a two-second motion sample into a judgment about long-term rhythm, responsiveness, repetition, or the whole game.

Prefer a browser controller already available in the environment. If Microsoft Playwright CLI is installed, its `video-start` and `video-stop` commands are suitable. Do not install dependencies or start a paid service without authorization.

### 3. Run deterministic motion analysis

Run the bundled analyzer on each recording:

```bash
python3 scripts/analyze_motion.py target.webm --output target-motion.json
python3 scripts/analyze_motion.py target.webm \
  --reference reference.webm \
  --exclude-center 0.35,0.35,0.65,0.85 \
  --output comparison-motion.json
```

Use `--exclude-center` when a mostly stationary player character would dominate the center of the frame. Inspect the JSON for:

- temporal motion coverage and static-pair rate;
- top, middle, and bottom motion energy, plus optical flow when OpenCV is available;
- bottom-to-middle and middle-to-top depth gradients;
- dominant flow direction and coherence;
- current-to-reference ratios.

Read [references/capture-and-metrics.md](references/capture-and-metrics.md) before interpreting values. Never convert these metrics into a universal “fun score.”

### 4. Dispatch a fresh independent reviewer

Spawn one read-only subagent after capture and measurement are complete. Give it only the evidence packet described in [references/independent-review.md](references/independent-review.md):

- observable claims and target feel;
- raw target/reference videos and selected stills;
- capture metadata and motion JSON;
- rubric and required JSON output schema.

Do not give it implementation history, the implementer's self-assessment, suspected defects, proposed fixes, or previous reviewer scores. Tell the reviewer not to edit files, invoke another reviewer, or inspect unrelated code.

Use a bounded review window: default to three minutes for footage up to 30 seconds. If the reviewer has not returned, send one concise request to finish with the available evidence and allow a final 30-second grace period. Then stop waiting. Record `review_status: incomplete` and `signoff_verdict: independent_review_incomplete`; the parent review does not substitute for the missing independent report.

If the user explicitly requests multiple reviewers, run them independently with identical evidence packets, then report agreement and disagreement without averaging away blockers.

### 5. Inspect the evidence yourself

The parent agent still performs a separate evidence pass:

- watch the full clip at normal speed;
- inspect the critical action at 0.25× or frame by frame;
- compare initial, transition, densest, failure, and settled states;
- check for clipping, foot sliding, root-motion mismatch, jitter, motionless backgrounds, scale popping, visual noise, weak contrast, and frame pacing;
- verify that motion comes from world progression rather than only a looping character or particle trail.

Do not reveal this assessment to the independent reviewer before its report is complete.

If normal-speed playback is unavailable, use a documented fallback: inspect every frame for clips up to five seconds; for longer clips, inspect a contact sheet plus dense frame sequences around critical actions. This fallback can support spatial and continuity observations, but it cannot establish audio, real-time pacing, rhythm, input latency, or responsiveness. Leave those score fields `null`, and do not issue full signoff.

### 6. Validate and synthesize

Save the reviewer response as JSON and validate it:

```bash
python3 scripts/validate_review.py review.json --require-independent
python3 scripts/validate_review.py review.json --require-independent --require-pass
python3 scripts/validate_review.py scoped-review.json --require-claim-pass
```

Synthesize three evidence classes separately:

1. **Observed:** timestamped visual or interaction findings.
2. **Measured:** video metadata, motion statistics, latency, frame counts, and comparison ratios.
3. **Inferred:** likely causes that are not directly proven.

When reviewer judgment and metrics disagree, investigate the discrepancy. Typical causes include particles, camera shake, looping foreground effects, cuts, HUD animation, or an incorrect exclusion region.

## Signoff gate

Keep the two conclusions separate:

- `claim_verdict` answers only the explicitly scoped visual claim and may pass with unrelated scores set to `null`.
- `signoff_verdict` answers whether the full seven-dimension independent QA gate passed.

Independent signoff passes only when all conditions hold:

- the critical player flow works with normal input;
- required recordings are present and reviewable;
- the reviewer is a fresh subagent with `reviewer_mode: independent`;
- all seven scores and timestamped observations are present;
- no Critical or High blocker remains;
- both `claim_verdict` and `signoff_verdict` are `pass`;
- reference-comparison claims have equivalent target/reference evidence;
- the report validator passes with `--require-independent --require-pass`.

Otherwise use the exact scoped and signoff verdicts from the schema; never silently upgrade an incomplete, scoped, or self review into full signoff.

## Required handoff

Return:

- scope and tested build;
- capture matrix and artifact paths;
- independent-review status;
- score table, assessed maximum, scoped claim verdict, and signoff verdict;
- timestamped blockers;
- measured evidence with limitations;
- disagreements between visual and numeric evidence;
- what was not tested;
- smallest next experiment or fix target.

Review the open-source methodology attribution in [references/upstream-methods.md](references/upstream-methods.md) before redistributing substantial adapted text.
