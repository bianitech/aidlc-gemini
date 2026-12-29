#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
mark_excalidraw.py — Add visible text labels for UI Component IDs in an Excalidraw file.

Requirements: no external package — stdlib only.

Preconditions:
    Elements in the .excalidraw file must have customData.componentId = "UI-NN"
    (injected by the AI before the script is run).
    The script adds a red text label at the top-left corner of each such element.

Usage:
    python3 mark_excalidraw.py <input.excalidraw> [output.excalidraw]
"""

import json
import random
import re
import sys
import time
from pathlib import Path
from typing import Optional


def _random_seed() -> int:
    return random.randint(1, 2**31 - 1)


def _make_label_element(component_id: str, x: float, y: float) -> list:
    """Create a badge (rounded rect + text) showing the UI Component ID at the top-left corner of the element."""
    now = int(time.time() * 1000)
    group_id = f"__label_group_{component_id}__"
    m = re.search(r"(\d+)$", component_id)
    display_text = m.group(1) if m else component_id
    pad_h, pad_v = 6, 3
    text_width = len(display_text) * 8
    badge_w = text_width + pad_h * 2
    badge_h = 20
    badge_x = x
    badge_y = y - badge_h - 2

    shared = {
        "angle": 0,
        "strokeColor": "#e03131",
        "strokeWidth": 1.5,
        "roughness": 0,
        "opacity": 100,
        "groupIds": [group_id],
        "seed": _random_seed(),
        "version": 1,
        "versionNonce": _random_seed(),
        "isDeleted": False,
        "boundElements": None,
        "updated": now,
        "link": None,
        "locked": False,
    }

    badge_rect = {
        **shared,
        "id": f"__label_{component_id}_bg__",
        "type": "rectangle",
        "x": badge_x,
        "y": badge_y,
        "width": badge_w,
        "height": badge_h,
        "backgroundColor": "#ffffff",
        "fillStyle": "solid",
        "roundness": {"type": 3, "value": 10},
    }

    label_text = {
        **shared,
        "id": f"__label_{component_id}__",
        "type": "text",
        "x": badge_x + pad_h,
        "y": badge_y + pad_v,
        "width": text_width,
        "height": badge_h - pad_v * 2,
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "roundness": None,
        "text": display_text,
        "fontSize": 12,
        "fontFamily": 3,
        "textAlign": "left",
        "verticalAlign": "top",
        "baseline": 14,
        "containerId": None,
        "originalText": display_text,
        "lineHeight": 1.25,
    }

    return [badge_rect, label_text]


def mark_excalidraw_ids(input_path: str, output_path: Optional[str] = None) -> None:
    input_file = Path(input_path)
    if not input_file.exists():
        print(f"Error: File not found: '{input_path}'")
        sys.exit(1)

    if output_path is None:
        output_path = str(
            input_file.with_name(input_file.stem + "_marked" + input_file.suffix)
        )

    data = json.loads(input_file.read_text(encoding="utf-8"))
    elements = data.get("elements", [])

    # Remove old labels created by the script (idempotent re-run)
    elements = [e for e in elements if not e.get("id", "").startswith("__label_")]

    new_labels = []
    marked = 0

    for el in elements:
        custom = el.get("customData") or {}
        component_id = custom.get("componentId")
        if not component_id:
            continue
        x = el.get("x", 0)
        y = el.get("y", 0)
        new_labels.extend(_make_label_element(component_id, x, y))
        marked += 1

    data["elements"] = elements + new_labels
    Path(output_path).write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Added {marked} UI Component ID label(s) → {output_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    in_path = sys.argv[1]
    out_path = sys.argv[2] if len(sys.argv) > 2 else None
    mark_excalidraw_ids(in_path, out_path)
