#!/usr/bin/env python3
"""Validate a VGGT evaluation manifest."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


REQUIRED_SCENE_KEYS = {
    "id",
    "input_type",
    "paths",
    "bucket",
    "target_outputs",
    "notes",
}

VALID_INPUT_TYPES = {"image-set"}
VALID_OUTPUTS = {"camera", "depth", "point_map", "tracks", "colmap"}


def validate_manifest(path: Path) -> None:
    manifest = json.loads(path.read_text(encoding="utf-8"))

    for key in ("project", "version", "model_family", "scenes", "outputs"):
        if key not in manifest:
            raise SystemExit(f"manifest missing key: {key}")

    if manifest["project"] != "vggt-research":
        raise SystemExit("project must be vggt-research")

    scenes = manifest["scenes"]
    if not isinstance(scenes, list) or not scenes:
        raise SystemExit("scenes must be a non-empty list")

    seen_ids: set[str] = set()
    for index, scene in enumerate(scenes, start=1):
        missing = REQUIRED_SCENE_KEYS - scene.keys()
        if missing:
            raise SystemExit(f"scene #{index} missing keys: {sorted(missing)}")
        if scene["id"] in seen_ids:
            raise SystemExit(f"duplicate scene id: {scene['id']}")
        seen_ids.add(scene["id"])
        if scene["input_type"] not in VALID_INPUT_TYPES:
            raise SystemExit(f"{scene['id']}: invalid input_type")
        paths = scene["paths"]
        if not isinstance(paths, list) or not paths:
            raise SystemExit(f"{scene['id']}: paths must be a non-empty list")
        outputs = scene["target_outputs"]
        if not isinstance(outputs, list) or not outputs:
            raise SystemExit(f"{scene['id']}: target_outputs must be a non-empty list")
        invalid_outputs = set(outputs) - VALID_OUTPUTS
        if invalid_outputs:
            raise SystemExit(f"{scene['id']}: invalid outputs {sorted(invalid_outputs)}")

    print(f"Validated {len(scenes)} scene entries.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "manifest",
        nargs="?",
        default="configs/eval_manifest.example.json",
        help="Path to evaluation manifest JSON.",
    )
    args = parser.parse_args()
    validate_manifest(Path(args.manifest))


if __name__ == "__main__":
    main()

