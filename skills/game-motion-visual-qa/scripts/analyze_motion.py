#!/usr/bin/env python3
"""Measure coarse runtime motion cues in gameplay video.

The output is evidence for visual review, not an automatic quality verdict.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import statistics
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    import cv2  # type: ignore
    import numpy as np  # type: ignore
except ImportError:  # pragma: no cover - depends on host environment
    cv2 = None
    np = None


REGIONS = ("full", "top", "middle", "bottom")


def parse_box(value: str) -> tuple[float, float, float, float]:
    try:
        box = tuple(float(part.strip()) for part in value.split(","))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("box values must be numbers") from exc
    if len(box) != 4:
        raise argparse.ArgumentTypeError("box must be x1,y1,x2,y2")
    x1, y1, x2, y2 = box
    if not (0 <= x1 < x2 <= 1 and 0 <= y1 < y2 <= 1):
        raise argparse.ArgumentTypeError(
            "box coordinates must satisfy 0 <= x1 < x2 <= 1 and 0 <= y1 < y2 <= 1"
        )
    return x1, y1, x2, y2


def safe_ratio(
    numerator: float | None, denominator: float | None
) -> float | None:
    if numerator is None or denominator is None or abs(denominator) < 1e-9:
        return None
    return round(numerator / denominator, 4)


def finite_float(value: Any, default: float = 0.0) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    return number if math.isfinite(number) else default


def median(values: list[float]) -> float:
    if not values:
        return 0.0
    return round(float(statistics.median(values)), 6)


def mean(values: list[float]) -> float:
    if not values:
        return 0.0
    return round(float(statistics.fmean(values)), 6)


def resize_gray(frame: np.ndarray, max_width: int) -> np.ndarray:
    height, width = frame.shape[:2]
    if width > max_width:
        scale = max_width / width
        frame = cv2.resize(
            frame,
            (max_width, max(1, round(height * scale))),
            interpolation=cv2.INTER_AREA,
        )
    return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)


def build_masks(
    height: int,
    width: int,
    exclude_center: tuple[float, float, float, float] | None,
) -> dict[str, np.ndarray]:
    valid = np.ones((height, width), dtype=bool)
    if exclude_center:
        x1, y1, x2, y2 = exclude_center
        valid[round(y1 * height) : round(y2 * height), round(x1 * width) : round(x2 * width)] = False

    first = height // 3
    second = (height * 2) // 3
    masks = {"full": valid.copy()}
    for name, start, end in (
        ("top", 0, first),
        ("middle", first, second),
        ("bottom", second, height),
    ):
        band = np.zeros((height, width), dtype=bool)
        band[start:end, :] = True
        masks[name] = valid & band
    return masks


def pair_stats(
    previous: np.ndarray,
    current: np.ndarray,
    masks: dict[str, np.ndarray],
    active_threshold: float,
) -> dict[str, dict[str, float]]:
    flow = cv2.calcOpticalFlowFarneback(
        previous,
        current,
        None,
        0.5,
        3,
        15,
        3,
        5,
        1.2,
        0,
    )
    dx = flow[..., 0]
    dy = flow[..., 1]
    magnitude = cv2.magnitude(dx, dy)
    difference = cv2.absdiff(previous, current).astype(np.float32) / 255.0

    output: dict[str, dict[str, float]] = {}
    for name, mask in masks.items():
        if not np.any(mask):
            raise ValueError(f"exclusion leaves the {name} region empty")

        regional_magnitude = magnitude[mask]
        regional_difference = difference[mask]
        active = regional_magnitude >= active_threshold

        active_ratio = float(np.mean(active))
        if np.any(active):
            active_dx = dx[mask][active]
            active_dy = dy[mask][active]
            active_mag = regional_magnitude[active]
            mean_dx = float(np.mean(active_dx))
            mean_dy = float(np.mean(active_dy))
            coherence = float(
                math.hypot(mean_dx, mean_dy) / max(float(np.mean(active_mag)), 1e-9)
            )
        else:
            mean_dx = 0.0
            mean_dy = 0.0
            coherence = 0.0

        output[name] = {
            "frame_diff_mean": float(np.mean(regional_difference)),
            "flow_p50_px": float(np.percentile(regional_magnitude, 50)),
            "flow_p75_px": float(np.percentile(regional_magnitude, 75)),
            "flow_p90_px": float(np.percentile(regional_magnitude, 90)),
            "active_flow_ratio": active_ratio,
            "mean_dx_px": mean_dx,
            "mean_dy_px": mean_dy,
            "direction_coherence": min(1.0, coherence),
        }
    return output


def analyze_video_opencv(
    path: Path,
    sample_fps: float,
    max_width: int,
    max_pairs: int,
    active_threshold: float,
    exclude_center: tuple[float, float, float, float] | None,
) -> dict[str, Any]:
    if cv2 is None or np is None:
        raise ValueError("OpenCV backend requires numpy and opencv-python")
    capture = cv2.VideoCapture(str(path))
    if not capture.isOpened():
        raise ValueError(f"cannot open video: {path}")

    source_fps = finite_float(capture.get(cv2.CAP_PROP_FPS), 30.0)
    if source_fps <= 0:
        source_fps = 30.0
    source_frames = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
    source_width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    source_height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
    sample_step = max(1, round(source_fps / sample_fps))

    samples: dict[str, dict[str, list[float]]] = {
        region: {
            "frame_diff_mean": [],
            "flow_p50_px": [],
            "flow_p75_px": [],
            "flow_p90_px": [],
            "active_flow_ratio": [],
            "mean_dx_px": [],
            "mean_dy_px": [],
            "direction_coherence": [],
        }
        for region in REGIONS
    }

    decoded_frames = 0
    sampled_frames = 0
    analyzed_pairs = 0
    previous: np.ndarray | None = None
    masks: dict[str, np.ndarray] | None = None

    while analyzed_pairs < max_pairs:
        ok, frame = capture.read()
        if not ok:
            break
        frame_index = decoded_frames
        decoded_frames += 1
        if frame_index % sample_step != 0:
            continue

        gray = resize_gray(frame, max_width)
        sampled_frames += 1
        if masks is None:
            masks = build_masks(gray.shape[0], gray.shape[1], exclude_center)
        if previous is None:
            previous = gray
            continue

        stats = pair_stats(previous, gray, masks, active_threshold)
        for region in REGIONS:
            for key, value in stats[region].items():
                samples[region][key].append(value)
        previous = gray
        analyzed_pairs += 1

    capture.release()

    if analyzed_pairs < 2:
        raise ValueError(
            f"video produced only {analyzed_pairs} analyzable frame pairs; provide a longer clip"
        )

    regions: dict[str, dict[str, float]] = {}
    for region in REGIONS:
        regions[region] = {
            "frame_diff_mean": mean(samples[region]["frame_diff_mean"]),
            "flow_p50_px": median(samples[region]["flow_p50_px"]),
            "flow_p75_px": median(samples[region]["flow_p75_px"]),
            "flow_p90_px": median(samples[region]["flow_p90_px"]),
            "active_flow_ratio": mean(samples[region]["active_flow_ratio"]),
            "mean_dx_px": mean(samples[region]["mean_dx_px"]),
            "mean_dy_px": mean(samples[region]["mean_dy_px"]),
            "direction_coherence": median(samples[region]["direction_coherence"]),
        }

    full_differences = samples["full"]["frame_diff_mean"]
    duration = source_frames / source_fps if source_frames > 0 else decoded_frames / source_fps
    warnings: list[str] = []
    if analyzed_pairs < 12:
        warnings.append("fewer than 12 frame pairs were analyzed; temporal metrics are weak")
    if exclude_center:
        warnings.append("a center exclusion was applied; keep target/reference exclusions identical")

    return {
        "path": str(path.resolve()),
        "source": {
            "width": source_width,
            "height": source_height,
            "fps": round(source_fps, 4),
            "frame_count": source_frames,
            "duration_seconds": round(duration, 4),
        },
        "analysis": {
            "backend": "opencv",
            "sample_fps_requested": sample_fps,
            "sample_step": sample_step,
            "sampled_frames": sampled_frames,
            "analyzed_pairs": analyzed_pairs,
            "working_width": int(previous.shape[1]) if previous is not None else 0,
            "working_height": int(previous.shape[0]) if previous is not None else 0,
            "active_threshold_px": active_threshold,
            "exclude_center": list(exclude_center) if exclude_center else None,
        },
        "temporal_motion_coverage": round(
            sum(value >= 0.005 for value in full_differences) / len(full_differences), 6
        ),
        "static_pair_rate": round(
            sum(value < 0.002 for value in full_differences) / len(full_differences), 6
        ),
        "regions": regions,
        "depth_proxies": {
            "bottom_to_middle_flow_ratio": safe_ratio(
                regions["bottom"]["flow_p75_px"], regions["middle"]["flow_p75_px"]
            ),
            "middle_to_top_flow_ratio": safe_ratio(
                regions["middle"]["flow_p75_px"], regions["top"]["flow_p75_px"]
            ),
            "bottom_to_middle_motion_ratio": safe_ratio(
                regions["bottom"]["frame_diff_mean"],
                regions["middle"]["frame_diff_mean"],
            ),
            "middle_to_top_motion_ratio": safe_ratio(
                regions["middle"]["frame_diff_mean"],
                regions["top"]["frame_diff_mean"],
            ),
        },
        "warnings": warnings,
    }


def probe_video(path: Path) -> dict[str, Any]:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise ValueError("ffprobe is required for the ffmpeg backend")
    command = [
        ffprobe,
        "-v",
        "error",
        "-select_streams",
        "v:0",
        "-show_entries",
        "stream=width,height,avg_frame_rate,nb_frames,duration:format=duration",
        "-of",
        "json",
        str(path),
    ]
    completed = subprocess.run(command, capture_output=True, text=True, check=False)
    if completed.returncode != 0:
        raise ValueError(f"ffprobe could not read {path}: {completed.stderr.strip()}")
    try:
        payload = json.loads(completed.stdout)
        stream = payload["streams"][0]
    except (json.JSONDecodeError, KeyError, IndexError) as exc:
        raise ValueError(f"ffprobe returned incomplete metadata for {path}") from exc

    rate = str(stream.get("avg_frame_rate", "0/1"))
    try:
        numerator, denominator = rate.split("/", 1)
        fps = float(numerator) / float(denominator)
    except (ValueError, ZeroDivisionError):
        fps = 0.0
    duration = finite_float(stream.get("duration")) or finite_float(
        payload.get("format", {}).get("duration")
    )
    frame_count = int(finite_float(stream.get("nb_frames")))
    if frame_count <= 0 and fps > 0 and duration > 0:
        frame_count = round(fps * duration)
    return {
        "width": int(stream["width"]),
        "height": int(stream["height"]),
        "fps": round(fps, 4),
        "frame_count": frame_count,
        "duration_seconds": round(duration, 4),
    }


def ffmpeg_region_differences(
    path: Path,
    sample_fps: float,
    working_width: int,
    working_height: int,
    max_pairs: int,
    region: str,
    exclude_center: tuple[float, float, float, float] | None,
) -> list[float]:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise ValueError("ffmpeg is required for the ffmpeg backend")

    filters = [f"fps={sample_fps}", f"scale={working_width}:{working_height}"]
    if exclude_center:
        x1, y1, x2, y2 = exclude_center
        x = round(x1 * working_width)
        y = round(y1 * working_height)
        width = max(1, round((x2 - x1) * working_width))
        height = max(1, round((y2 - y1) * working_height))
        filters.append(
            f"drawbox=x={x}:y={y}:w={width}:h={height}:color=black:t=fill"
        )

    first = working_height // 3
    second = (working_height * 2) // 3
    if region == "top":
        filters.append(f"crop={working_width}:{first}:0:0")
    elif region == "middle":
        filters.append(f"crop={working_width}:{second - first}:0:{first}")
    elif region == "bottom":
        filters.append(f"crop={working_width}:{working_height - second}:0:{second}")
    elif region != "full":
        raise ValueError(f"unknown analysis region: {region}")

    filters.extend(
        [
            "format=gray",
            "tblend=all_mode=difference",
            "signalstats",
            "metadata=print:file=-",
        ]
    )
    command = [
        ffmpeg,
        "-v",
        "error",
        "-i",
        str(path),
        "-vf",
        ",".join(filters),
        "-frames:v",
        str(max_pairs),
        "-f",
        "null",
        "-",
    ]
    completed = subprocess.run(command, capture_output=True, text=True, check=False)
    if completed.returncode != 0:
        detail = (completed.stderr or completed.stdout).strip()
        raise ValueError(f"ffmpeg analysis failed for {path} ({region}): {detail}")
    metadata = completed.stdout + "\n" + completed.stderr
    values = [
        float(match) / 255.0
        for match in re.findall(r"lavfi\.signalstats\.YAVG=([0-9.]+)", metadata)
    ]
    if len(values) < 2:
        raise ValueError(
            f"ffmpeg produced only {len(values)} frame differences for {path} ({region})"
        )
    return values


def analyze_video_ffmpeg(
    path: Path,
    sample_fps: float,
    max_width: int,
    max_pairs: int,
    active_threshold: float,
    exclude_center: tuple[float, float, float, float] | None,
) -> dict[str, Any]:
    source = probe_video(path)
    if source["width"] <= 0 or source["height"] <= 0:
        raise ValueError(f"video has invalid dimensions: {path}")
    working_width = min(max_width, source["width"])
    working_width -= working_width % 2
    working_height = round(source["height"] * working_width / source["width"])
    working_height = max(6, working_height - working_height % 2)

    differences = {
        region: ffmpeg_region_differences(
            path,
            sample_fps,
            working_width,
            working_height,
            max_pairs,
            region,
            exclude_center,
        )
        for region in REGIONS
    }
    analyzed_pairs = min(len(values) for values in differences.values())
    regions: dict[str, dict[str, float | None]] = {}
    for region in REGIONS:
        values = differences[region][:analyzed_pairs]
        regions[region] = {
            "frame_diff_mean": mean(values),
            "flow_p50_px": None,
            "flow_p75_px": None,
            "flow_p90_px": None,
            "active_flow_ratio": None,
            "mean_dx_px": None,
            "mean_dy_px": None,
            "direction_coherence": None,
        }

    full_differences = differences["full"][:analyzed_pairs]
    warnings = [
        "ffmpeg fallback reports frame-difference motion energy; optical-flow fields are null"
    ]
    if analyzed_pairs < 12:
        warnings.append("fewer than 12 frame pairs were analyzed; temporal metrics are weak")
    if exclude_center:
        warnings.append("a center exclusion was applied; keep target/reference exclusions identical")

    return {
        "path": str(path.resolve()),
        "source": source,
        "analysis": {
            "backend": "ffmpeg",
            "sample_fps_requested": sample_fps,
            "sample_step": None,
            "sampled_frames": analyzed_pairs + 1,
            "analyzed_pairs": analyzed_pairs,
            "working_width": working_width,
            "working_height": working_height,
            "active_threshold_px": active_threshold,
            "exclude_center": list(exclude_center) if exclude_center else None,
        },
        "temporal_motion_coverage": round(
            sum(value >= 0.005 for value in full_differences) / len(full_differences), 6
        ),
        "static_pair_rate": round(
            sum(value < 0.002 for value in full_differences) / len(full_differences), 6
        ),
        "regions": regions,
        "depth_proxies": {
            "bottom_to_middle_flow_ratio": None,
            "middle_to_top_flow_ratio": None,
            "bottom_to_middle_motion_ratio": safe_ratio(
                regions["bottom"]["frame_diff_mean"],
                regions["middle"]["frame_diff_mean"],
            ),
            "middle_to_top_motion_ratio": safe_ratio(
                regions["middle"]["frame_diff_mean"],
                regions["top"]["frame_diff_mean"],
            ),
        },
        "warnings": warnings,
    }


def analyze_video(
    path: Path,
    sample_fps: float,
    max_width: int,
    max_pairs: int,
    active_threshold: float,
    exclude_center: tuple[float, float, float, float] | None,
    backend: str,
) -> dict[str, Any]:
    selected = backend
    if selected == "auto":
        selected = "opencv" if cv2 is not None and np is not None else "ffmpeg"
    if selected == "opencv":
        return analyze_video_opencv(
            path,
            sample_fps,
            max_width,
            max_pairs,
            active_threshold,
            exclude_center,
        )
    return analyze_video_ffmpeg(
        path,
        sample_fps,
        max_width,
        max_pairs,
        active_threshold,
        exclude_center,
    )


def compare(target: dict[str, Any], reference: dict[str, Any]) -> dict[str, Any]:
    target_source = target["source"]
    reference_source = reference["source"]
    warnings: list[str] = []
    if (target_source["width"], target_source["height"]) != (
        reference_source["width"],
        reference_source["height"],
    ):
        warnings.append("target and reference dimensions differ")
    if safe_ratio(target_source["duration_seconds"], reference_source["duration_seconds"]):
        duration_ratio = target_source["duration_seconds"] / reference_source["duration_seconds"]
        if not 0.8 <= duration_ratio <= 1.25:
            warnings.append("target and reference durations differ by more than 25%")

    def metric_ratio(region: str, metric: str) -> float | None:
        return safe_ratio(
            target["regions"][region][metric], reference["regions"][region][metric]
        )

    ratios = {
        "temporal_motion_coverage_ratio": safe_ratio(
            target["temporal_motion_coverage"], reference["temporal_motion_coverage"]
        ),
        "full_flow_p75_ratio": metric_ratio("full", "flow_p75_px"),
        "top_flow_p75_ratio": metric_ratio("top", "flow_p75_px"),
        "middle_flow_p75_ratio": metric_ratio("middle", "flow_p75_px"),
        "bottom_flow_p75_ratio": metric_ratio("bottom", "flow_p75_px"),
        "full_active_flow_ratio": metric_ratio("full", "active_flow_ratio"),
        "direction_coherence_ratio": metric_ratio("full", "direction_coherence"),
        "full_frame_diff_ratio": metric_ratio("full", "frame_diff_mean"),
        "top_frame_diff_ratio": metric_ratio("top", "frame_diff_mean"),
        "middle_frame_diff_ratio": metric_ratio("middle", "frame_diff_mean"),
        "bottom_frame_diff_ratio": metric_ratio("bottom", "frame_diff_mean"),
        "bottom_to_middle_flow_depth_ratio": safe_ratio(
            target["depth_proxies"]["bottom_to_middle_flow_ratio"],
            reference["depth_proxies"]["bottom_to_middle_flow_ratio"],
        ),
        "middle_to_top_flow_depth_ratio": safe_ratio(
            target["depth_proxies"]["middle_to_top_flow_ratio"],
            reference["depth_proxies"]["middle_to_top_flow_ratio"],
        ),
        "bottom_to_middle_motion_depth_ratio": safe_ratio(
            target["depth_proxies"]["bottom_to_middle_motion_ratio"],
            reference["depth_proxies"]["bottom_to_middle_motion_ratio"],
        ),
        "middle_to_top_motion_depth_ratio": safe_ratio(
            target["depth_proxies"]["middle_to_top_motion_ratio"],
            reference["depth_proxies"]["middle_to_top_motion_ratio"],
        ),
    }
    unavailable = [name for name, value in ratios.items() if value is None]
    if unavailable:
        warnings.append(
            f"{len(unavailable)} comparison ratios are unavailable because reference "
            "metrics are zero or the selected backend did not report them; inspect "
            "per-video values directly"
        )

    return {"target_to_reference": ratios, "warnings": warnings}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path, help="target gameplay video")
    parser.add_argument("--reference", type=Path, help="optional reference gameplay video")
    parser.add_argument("--output", type=Path, help="write JSON to this path")
    parser.add_argument("--sample-fps", type=float, default=12.0)
    parser.add_argument("--max-width", type=int, default=640)
    parser.add_argument("--max-pairs", type=int, default=360)
    parser.add_argument("--active-threshold", type=float, default=0.5)
    parser.add_argument("--exclude-center", type=parse_box)
    parser.add_argument(
        "--backend",
        choices=("auto", "opencv", "ffmpeg"),
        default="auto",
        help="auto uses OpenCV when available, otherwise the ffmpeg fallback",
    )
    parser.add_argument("--pretty", action="store_true")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.sample_fps <= 0 or args.max_width < 64 or args.max_pairs < 2:
        print("sample-fps must be > 0, max-width >= 64, and max-pairs >= 2", file=sys.stderr)
        return 2
    if args.active_threshold < 0:
        print("active-threshold must be >= 0", file=sys.stderr)
        return 2
    if not args.video.is_file():
        print(f"video does not exist: {args.video}", file=sys.stderr)
        return 2
    if args.reference and not args.reference.is_file():
        print(f"reference does not exist: {args.reference}", file=sys.stderr)
        return 2

    try:
        target = analyze_video(
            args.video,
            args.sample_fps,
            args.max_width,
            args.max_pairs,
            args.active_threshold,
            args.exclude_center,
            args.backend,
        )
        reference = None
        comparison = None
        if args.reference:
            reference = analyze_video(
                args.reference,
                args.sample_fps,
                args.max_width,
                args.max_pairs,
                args.active_threshold,
                args.exclude_center,
                args.backend,
            )
            comparison = compare(target, reference)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    result = {
        "analysis_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "target": target,
        "reference": reference,
        "comparison": comparison,
        "interpretation_notes": [
            "These are motion cues, not an automatic quality verdict.",
            "Visually inspect the complete clips and investigate particles, cuts, shake, or HUD motion.",
        ],
    }
    serialized = json.dumps(result, indent=2 if args.pretty or args.output else None, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized + "\n", encoding="utf-8")
        print(str(args.output.resolve()))
    else:
        print(serialized)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
