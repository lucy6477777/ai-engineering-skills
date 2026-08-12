# Runtime game-motion review rubric

Use this rubric for recorded or live gameplay. Score each assessed dimension from 0 to 2 and attach at least one timestamped observation. Use `null` when the evidence cannot honestly assess a dimension. A score without evidence is invalid; `null` is not a failure.

## Scoring dimensions

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Forward motion | Character or vehicle loops while the world reads as static | Some world motion exists, but progression or speed is weak/inconsistent | Continuous world progression is unmistakable at normal speed |
| Depth cues | No useful scale growth, convergence, occlusion, or layer separation | One or two cues exist but conflict or remain subtle | Near/mid/far cues agree and create stable spatial travel |
| Responsiveness | Critical input response begins after 100 ms or feels disconnected | 50–100 ms, or readable but slightly delayed | Under 50 ms where the genre requires it, with immediate visible acknowledgment |
| Rhythm | Long accidental gaps or monotonous unchanging cadence | Mostly coherent with occasional dead or overloaded sections | Clear tension/release and authored changes over the sampled loop |
| Animation quality | Missing states, clipping, jitter, foot sliding, scale popping, or broken transitions | Minor defects or weak anticipation/recovery | Intentional frames, readable anticipation/action/recovery, stable identity and scale |
| Visual cohesion | Assets, lighting, palette, pixel density, or effects visibly conflict | Mostly consistent with localized mismatch | Art, effects, UI, and motion share one deliberate visual language |
| Readability and stability | Critical action is obscured, clipped, or unstable | Understandable with intermittent clutter or pacing issues | Player, hazards, goals, and state changes remain readable throughout |

For a scoped diagnosis, report `total / max_total`, where `max_total` is twice the number of assessed dimensions. For full signoff, all seven dimensions are required and the maximum is 14.

The total summarizes coverage; it does not override blockers.

## Scoped claim verdict

| Verdict | Conditions |
| --- | --- |
| `pass` | The explicitly scoped claim is supported, every assessed score is at least 1, and no Critical or High blocker contradicts it |
| `conditional` | Evidence partially supports the claim, confidence is limited, or only Medium blockers remain |
| `fail` | An assessed dimension is 0 or a Critical/High blocker contradicts the scoped claim |
| `not_assessed` | The reviewer did not complete or the evidence cannot support the requested claim |

Do not infer a scoped threshold from `total / max_total`; the individual evidence and blockers decide the claim.

## Full signoff verdict

| Verdict | Conditions |
| --- | --- |
| `pass` | Independent complete review; all seven dimensions assessed; total at least 11/14; every score at least 1; claim passes; no Critical/High blockers |
| `conditional` | Complete review, but a required comparison/capture is missing, total is 8–10, or Medium blockers remain |
| `fail` | Full evidence was reviewed and total is below 8, any dimension is 0, or Critical/High blockers remain |
| `not_requested` | The work is a scoped diagnosis rather than full signoff |
| `self_review` | Review was not isolated; never use for independent signoff |
| `independent_review_incomplete` | A fresh reviewer was dispatched but did not return a complete report within the bounded review window |

## Severity

- **Critical:** Prevents meaningful play or creates a health/safety risk, such as black screen, severe flashing, or a visually blocked critical action.
- **High:** Always visible in the main loop or directly contradicts the requested experience, such as a static world in a forward-runner, persistent clipping, missing main animation, or unreadable hazards.
- **Medium:** Noticeable during normal play but does not destroy the main experience, such as intermittent popping, weak parallax, or a secondary transition defect.
- **Low:** Requires deliberate inspection or frame stepping, such as isolated sub-pixel jitter or a minor secondary alignment issue.

Frequency can raise or lower severity by one level. Never lower a main-loop contradiction below High.

## Evidence rules

Every Critical or High finding must include:

- timestamp or interaction step;
- visible symptom;
- affected player claim;
- at least one corroborating observation or metric;
- confidence: `high`, `medium`, or `low`;
- a proposed next experiment, not an unverified root cause stated as fact.

Positive claims use the same evidence standard. Avoid “smooth,” “polished,” “immersive,” or “feels good” without describing the visible behavior.

## Genre-specific forward-motion checks

For behind-the-character runners, racers, sledding, or tunnel movement, inspect:

- ground markings or texture expanding from a stable vanishing region;
- near objects crossing the screen faster than far objects;
- obstacles growing continuously before passing or colliding;
- side walls, trees, posts, or shadows producing lateral or radial flow;
- the avatar remaining camera-relative while the world state changes;
- periodic landmarks that prove distance rather than an endlessly repeating short loop;
- speed changes affecting multiple depth layers, not only trails or particles.

A stationary avatar is not itself a defect. A stationary avatar plus a nearly static world is.

## Common false signals

- Snow, rain, particles, flames, trails, or animated HUDs can raise motion energy without world progression.
- Screen shake can create high global flow while destroying directional coherence.
- Hard cuts and fades can inflate frame differences.
- A single moving foreground layer can hide a static mid/far world.
- Repeating texture scroll can imply speed briefly but fail to establish distance or obstacle approach.
