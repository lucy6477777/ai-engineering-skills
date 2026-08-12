#!/usr/bin/env python3
"""Validate a game-motion visual QA reviewer JSON report."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


SCORE_KEYS = (
    "forward_motion",
    "depth_cues",
    "responsiveness",
    "rhythm",
    "animation_quality",
    "visual_cohesion",
    "readability_stability",
)
VALID_MODES = {"independent", "self_review"}
VALID_REVIEW_STATUS = {"complete", "incomplete"}
VALID_CLAIM_VERDICTS = {"pass", "conditional", "fail", "not_assessed"}
VALID_SIGNOFF_VERDICTS = {
    "pass",
    "conditional",
    "fail",
    "not_requested",
    "self_review",
    "independent_review_incomplete",
}
VALID_CONFIDENCE = {"high", "medium", "low"}
VALID_SEVERITY = {"critical", "high", "medium", "low"}


def nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_report(
    report: dict[str, Any],
    require_independent: bool,
    require_pass: bool,
    require_claim_pass: bool,
    check_artifacts: bool,
) -> list[str]:
    errors: list[str] = []

    if report.get("schema_version") != 2:
        errors.append("schema_version must be 2")

    mode = report.get("reviewer_mode")
    if mode not in VALID_MODES:
        errors.append("reviewer_mode must be independent or self_review")

    review_status = report.get("review_status")
    if review_status not in VALID_REVIEW_STATUS:
        errors.append("review_status must be complete or incomplete")
    if require_independent and not (
        mode == "independent" and review_status == "complete"
    ):
        errors.append("a complete independent review is required")

    if not nonempty_string(report.get("scope")):
        errors.append("scope must be a non-empty string")

    artifacts = report.get("artifacts_reviewed")
    if not isinstance(artifacts, list) or not artifacts or not all(
        nonempty_string(item) for item in artifacts
    ):
        errors.append("artifacts_reviewed must be a non-empty list of paths")
    elif check_artifacts:
        for item in artifacts:
            if not Path(item).is_file():
                errors.append(f"artifact does not exist: {item}")

    scores = report.get("scores")
    calculated_total: int | None = None
    calculated_max_total: int | None = None
    assessed_scores: list[int] = []
    if not isinstance(scores, dict):
        errors.append("scores must be an object")
    else:
        missing = [key for key in SCORE_KEYS if key not in scores]
        extra = [key for key in scores if key not in SCORE_KEYS]
        if missing:
            errors.append(f"scores missing keys: {', '.join(missing)}")
        if extra:
            errors.append(f"scores has unexpected keys: {', '.join(extra)}")

        scores_are_valid = not missing and not extra
        for key in SCORE_KEYS:
            value = scores.get(key)
            if value is None:
                continue
            if (
                not isinstance(value, int)
                or isinstance(value, bool)
                or not 0 <= value <= 2
            ):
                errors.append(f"scores.{key} must be null or an integer from 0 to 2")
                scores_are_valid = False
            else:
                assessed_scores.append(value)

        if scores_are_valid:
            calculated_total = sum(assessed_scores)
            calculated_max_total = 2 * len(assessed_scores)

    total = report.get("total")
    if not isinstance(total, int) or isinstance(total, bool):
        errors.append("total must be an integer")
    elif calculated_total is not None and total != calculated_total:
        errors.append(f"total must equal assessed score sum {calculated_total}, got {total}")

    max_total = report.get("max_total")
    if not isinstance(max_total, int) or isinstance(max_total, bool):
        errors.append("max_total must be an integer")
    elif calculated_max_total is not None and max_total != calculated_max_total:
        errors.append(
            f"max_total must equal twice the assessed score count "
            f"({calculated_max_total}), got {max_total}"
        )

    observations = report.get("observations")
    if not isinstance(observations, list):
        errors.append("observations must be a list")
    else:
        if review_status == "complete" and not observations:
            errors.append("a complete review requires at least one observation")
        for index, observation in enumerate(observations):
            if not isinstance(observation, dict):
                errors.append(f"observations[{index}] must be an object")
                continue
            for key in ("timestamp", "channel", "observation", "claim"):
                if not nonempty_string(observation.get(key)):
                    errors.append(f"observations[{index}].{key} must be non-empty")
            if observation.get("confidence") not in VALID_CONFIDENCE:
                errors.append(
                    f"observations[{index}].confidence must be high, medium, or low"
                )

    measurements = report.get("measurements_used")
    if not isinstance(measurements, list):
        errors.append("measurements_used must be a list")

    blockers = report.get("blockers")
    blocking_findings = 0
    if not isinstance(blockers, list):
        errors.append("blockers must be a list")
    else:
        for index, blocker in enumerate(blockers):
            if not isinstance(blocker, dict):
                errors.append(f"blockers[{index}] must be an object")
                continue
            severity = blocker.get("severity")
            if severity not in VALID_SEVERITY:
                errors.append(
                    f"blockers[{index}].severity must be critical, high, medium, or low"
                )
            if severity in {"critical", "high"}:
                blocking_findings += 1
                if not nonempty_string(blocker.get("timestamp")):
                    errors.append(f"blockers[{index}].timestamp is required for {severity}")
                evidence = blocker.get("evidence")
                if not isinstance(evidence, list) or not evidence or not all(
                    nonempty_string(item) for item in evidence
                ):
                    errors.append(
                        f"blockers[{index}].evidence must be a non-empty string list "
                        f"for {severity}"
                    )
            for key in ("finding", "next_experiment"):
                if not nonempty_string(blocker.get(key)):
                    errors.append(f"blockers[{index}].{key} must be non-empty")

    limitations = report.get("limitations")
    if not isinstance(limitations, list):
        errors.append("limitations must be a list")

    claim_verdict = report.get("claim_verdict")
    if claim_verdict not in VALID_CLAIM_VERDICTS:
        errors.append(
            "claim_verdict must be pass, conditional, fail, or not_assessed"
        )

    signoff_verdict = report.get("signoff_verdict")
    if signoff_verdict not in VALID_SIGNOFF_VERDICTS:
        errors.append(
            "signoff_verdict must be pass, conditional, fail, not_requested, "
            "self_review, or independent_review_incomplete"
        )

    if review_status == "complete":
        if not assessed_scores:
            errors.append("a complete review requires at least one assessed score")
        if signoff_verdict == "independent_review_incomplete":
            errors.append(
                "complete review cannot use independent_review_incomplete signoff"
            )
    elif review_status == "incomplete":
        if mode != "independent":
            errors.append("incomplete review status is reserved for independent review")
        if claim_verdict != "not_assessed":
            errors.append("incomplete review must use claim_verdict not_assessed")
        if signoff_verdict != "independent_review_incomplete":
            errors.append(
                "incomplete review must use signoff_verdict "
                "independent_review_incomplete"
            )

    if mode == "self_review" and signoff_verdict != "self_review":
        errors.append("self_review mode must use signoff_verdict self_review")
    if signoff_verdict == "self_review" and mode != "self_review":
        errors.append("signoff_verdict self_review requires self_review mode")
    if signoff_verdict == "independent_review_incomplete" and not (
        mode == "independent" and review_status == "incomplete"
    ):
        errors.append(
            "independent_review_incomplete requires independent mode and incomplete status"
        )

    if claim_verdict == "pass":
        if not assessed_scores:
            errors.append("claim pass requires at least one assessed score")
        if any(score == 0 for score in assessed_scores):
            errors.append("claim pass requires every assessed score to be at least 1")
        if blocking_findings:
            errors.append(
                "claim pass is invalid while Critical or High blockers remain"
            )

    if signoff_verdict == "pass":
        if mode != "independent" or review_status != "complete":
            errors.append("signoff pass requires a complete independent review")
        if len(assessed_scores) != len(SCORE_KEYS):
            errors.append("signoff pass requires all seven dimensions to be assessed")
        if calculated_total is not None and calculated_total < 11:
            errors.append("signoff pass requires total >= 11")
        if any(score == 0 for score in assessed_scores):
            errors.append("signoff pass requires every score to be at least 1")
        if claim_verdict != "pass":
            errors.append("signoff pass requires claim_verdict pass")
        if blocking_findings:
            errors.append(
                "signoff pass is invalid while Critical or High blockers remain"
            )

    if require_pass and signoff_verdict != "pass":
        errors.append(f"full signoff pass is required, got {signoff_verdict!r}")
    if require_claim_pass and claim_verdict != "pass":
        errors.append(f"claim pass is required, got {claim_verdict!r}")

    return errors


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--require-independent", action="store_true")
    parser.add_argument(
        "--require-pass",
        action="store_true",
        help="require full independent signoff, not only a scoped claim pass",
    )
    parser.add_argument(
        "--require-claim-pass",
        action="store_true",
        help="require the explicitly scoped claim to pass",
    )
    parser.add_argument("--check-artifacts", action="store_true")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        report = json.loads(args.report.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"report does not exist: {args.report}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"invalid JSON: {exc}", file=sys.stderr)
        return 2

    if not isinstance(report, dict):
        print("review report root must be an object", file=sys.stderr)
        return 2

    errors = validate_report(
        report,
        require_independent=args.require_independent,
        require_pass=args.require_pass,
        require_claim_pass=args.require_claim_pass,
        check_artifacts=args.check_artifacts,
    )
    if errors:
        print("review validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(
        json.dumps(
            {
                "valid": True,
                "reviewer_mode": report["reviewer_mode"],
                "review_status": report["review_status"],
                "claim_verdict": report["claim_verdict"],
                "signoff_verdict": report["signoff_verdict"],
                "total": report["total"],
                "max_total": report["max_total"],
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
