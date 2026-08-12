# Independent reviewer protocol

## Contents

1. Isolation contract
2. Evidence packet
3. Reviewer prompt
4. Output schema
5. Parent synthesis

## 1. Isolation contract

Use a fresh read-only subagent. The reviewer must not receive:

- implementation chat history;
- source-code explanations or developer intent beyond the observable target;
- the implementer's self-review;
- suspected defects or preferred fixes;
- earlier scores or pass thresholds beyond the common rubric;
- instructions to justify a claimed success.

The reviewer may receive the target feel because it is a product requirement, not an implementation explanation.

The reviewer must not edit files, run repairs, invoke nested agents, or inspect unrelated source. It returns findings only.

If no fresh subagent is available, run the same rubric in the parent and set:

```json
{"reviewer_mode": "self_review", "review_status": "complete", "signoff_verdict": "self_review"}
```

Never describe that result as independent verification.

## 2. Evidence packet

Create a temporary or task-local packet containing only:

```text
review-packet/
  claims.md
  capture.json
  target.webm
  target-motion.json
  reference.webm          # optional
  comparison-motion.json # optional
  stills/                 # selected states, optional
```

`claims.md` contains scope, target feel, observable claims, controls, target platform, and explicit exclusions. It must not contain conclusions.

Before dispatch, verify every path exists and the videos open. Do not place the packet where the reviewer will discover unrelated prior reports.

## 3. Reviewer prompt

Use this prompt with absolute paths filled in:

```text
Independently review the runtime game-motion evidence in <packet path>.

Read claims.md, capture.json, the motion JSON, and references/rubric.md. Inspect the
entire target video at normal speed, then inspect critical moments frame by frame or
at reduced speed. If a reference video exists, compare equivalent moments without
assuming the target should pass.

You are a read-only reviewer. Do not inspect implementation history or unrelated
source, do not edit files, do not invoke another agent, and do not propose code.
Separate observations, measurements, and inferred causes. Treat particles, cuts,
screen shake, and HUD animation as possible metric contamination.

Return only JSON matching the schema in independent-review.md. Use
reviewer_mode="independent". Every non-null score and High/Critical finding needs
timestamped evidence. Use null for dimensions the evidence cannot establish. If
evidence is missing or unreadable, lower confidence and do not pass.
```

Do not append the parent agent's diagnosis to this prompt.

### Bounded wait and incomplete review

For footage up to 30 seconds, allow the reviewer up to three minutes by default. If it has not returned, send one concise completion request and allow a final 30-second grace period. If it still does not return, stop waiting and preserve an explicit incomplete record. Do not replace it with the parent's judgment:

```json
{
  "schema_version": 2,
  "reviewer_mode": "independent",
  "review_status": "incomplete",
  "claim_verdict": "not_assessed",
  "signoff_verdict": "independent_review_incomplete"
}
```

The saved incomplete record still includes all schema fields; scores may all be `null`, observations may be empty, and limitations should explain the timeout or tool failure.

## 4. Output schema

```json
{
  "schema_version": 2,
  "reviewer_mode": "independent",
  "review_status": "complete",
  "scope": "whether the supplied clip shows continuous visible forward progression",
  "artifacts_reviewed": ["/abs/path/target.webm"],
  "scores": {
    "forward_motion": 2,
    "depth_cues": 2,
    "responsiveness": null,
    "rhythm": null,
    "animation_quality": 1,
    "visual_cohesion": 1,
    "readability_stability": 2
  },
  "total": 8,
  "max_total": 10,
  "observations": [
    {
      "timestamp": "00:03.200",
      "channel": "world-motion",
      "observation": "Near obstacle grows continuously while ground markings expand away from the vanishing region.",
      "claim": "Forward travel is unmistakable",
      "confidence": "high"
    }
  ],
  "measurements_used": [
    {
      "metric": "bottom_to_middle_flow_ratio",
      "value": 1.1,
      "interpretation": "Weak near-field separation; particles may inflate both bands."
    }
  ],
  "blockers": [],
  "limitations": [
    "The supplied clip has no synchronized input events, so responsiveness was not assessed.",
    "The short duration cannot establish long-term rhythm or non-repetition."
  ],
  "claim_verdict": "pass",
  "signoff_verdict": "not_requested"
}
```

Required score keys are exact. Each score is an integer from 0 to 2 or `null` when not assessed. `total` is the sum of assessed scores, and `max_total` is twice their count.

Valid `claim_verdict` values are `pass`, `conditional`, `fail`, and `not_assessed`. Valid `signoff_verdict` values are `pass`, `conditional`, `fail`, `not_requested`, `self_review`, and `independent_review_incomplete`.

Use `signoff_verdict: pass` only for a complete independent review with all seven dimensions assessed, total at least 11/14, every score at least 1, `claim_verdict: pass`, and no Critical or High blockers. A scoped claim may pass while full signoff remains `not_requested`.

## 5. Parent synthesis

After validation:

- quote or summarize the independent findings without changing severity;
- add the parent's separate observations under a different label;
- identify agreement, disagreement, and unresolved evidence gaps;
- investigate contradictions instead of averaging scores;
- keep a blocking reviewer finding blocking until new evidence disproves it or the user explicitly accepts the risk;
- report the scoped claim verdict separately from full signoff status;
- never ask the original implementer to be the sole final reviewer.
