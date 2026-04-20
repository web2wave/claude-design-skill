#!/usr/bin/env python3
"""Validate a web2wave quiz screens JSON file before import.

Usage:
    python scripts/validate.py path/to/screens.json
    python scripts/validate.py < screens.json          # stdin

Exit code: 0 if valid, 1 otherwise. Prints a list of issues grouped by screen.

Checks:
- Top-level is a non-empty array
- Each screen has non-empty string `id` and array `content`
- `id` values are unique
- Each block has a `type` field (string)
- Block types match the known catalog (loaded from references/blocks/index.md)
- `css_variables` keys start with `--`
- Asset URLs (`src`, `background_image`) are https:// or empty
- `_property_overrides` structure is valid
- At least one screen has a terminal block (button / options / form)
"""
from __future__ import annotations
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCKS_INDEX = ROOT / "references" / "blocks" / "index.md"

VALID_OPERATORS = {
    "exists", "not exists", "==", "!=", ">", "<",
    "contains", "not contains", "in", "not in",
}
TERMINAL_BLOCKS = {
    "button", "button-link", "pay-button", "one-click-pay-button",
    "options", "options-multiple", "options-images", "options-multiple-images",
    "options-images-small", "options-audio", "options-evaluation", "options-vertical",
    "email", "text", "password", "number", "date", "date-format",
    "time-input", "time-format",
    "range-slider", "range-4-variants", "text-range-slider",
    "redirect-url", "progress-bars", "progress-circle",
    "auto-swiper", "auto-swiper-reviews",
}


def load_known_types() -> set[str]:
    """Parse block types from references/blocks/index.md."""
    if not BLOCKS_INDEX.exists():
        return set()
    types = set()
    pattern = re.compile(r"\*\*([a-z0-9-]+)\*\*")
    for line in BLOCKS_INDEX.read_text().splitlines():
        line = line.strip()
        if not line.startswith("- "):
            continue
        m = pattern.search(line)
        if m:
            types.add(m.group(1))
    return types


def validate_css_variables(cv, path, issues):
    if not isinstance(cv, dict):
        issues.append(f"{path}: css_variables must be an object, got {type(cv).__name__}")
        return
    for key in cv:
        if not isinstance(key, str) or not key.startswith("--"):
            issues.append(f"{path}: css_variables key `{key}` must start with `--`")


def validate_url(value, field, path, issues):
    if not value:
        return
    if not isinstance(value, str):
        issues.append(f"{path}.{field}: expected string, got {type(value).__name__}")
        return
    if value.startswith("http://"):
        issues.append(f"{path}.{field}: insecure URL (use https://): {value}")


def validate_property_overrides(po, path, issues):
    if not isinstance(po, dict):
        issues.append(f"{path}._property_overrides: must be an object")
        return
    for prop, rules in po.items():
        if not isinstance(rules, list):
            issues.append(f"{path}._property_overrides.{prop}: must be an array")
            continue
        for i, rule in enumerate(rules):
            rpath = f"{path}._property_overrides.{prop}[{i}]"
            if not isinstance(rule, dict):
                issues.append(f"{rpath}: must be an object")
                continue
            if "value" not in rule:
                issues.append(f"{rpath}: missing `value`")
            if "conditions" not in rule:
                issues.append(f"{rpath}: missing `conditions`")
                continue
            validate_conditions(rule["conditions"], f"{rpath}.conditions", issues)


def validate_conditions(c, path, issues):
    if not isinstance(c, dict):
        issues.append(f"{path}: must be an object")
        return
    ctype = c.get("type")
    if ctype not in ("AND", "OR"):
        issues.append(f"{path}.type: expected 'AND' or 'OR', got {ctype!r}")
    rules = c.get("rules")
    if not isinstance(rules, list):
        issues.append(f"{path}.rules: must be an array")
        return
    for i, r in enumerate(rules):
        rpath = f"{path}.rules[{i}]"
        if not isinstance(r, dict):
            issues.append(f"{rpath}: must be an object")
            continue
        # nested group
        if "type" in r and "rules" in r:
            validate_conditions(r, rpath, issues)
            continue
        if "property" not in r:
            issues.append(f"{rpath}: missing `property`")
        op = r.get("operator")
        if op not in VALID_OPERATORS:
            issues.append(f"{rpath}.operator: unknown operator {op!r}")
        if "value" not in r:
            issues.append(f"{rpath}: missing `value`")


def validate_block(block, path, issues, known_types):
    if not isinstance(block, dict):
        issues.append(f"{path}: block must be an object")
        return None
    btype = block.get("type")
    if not btype or not isinstance(btype, str):
        issues.append(f"{path}.type: missing or not a string")
        return None
    if known_types and btype not in known_types:
        issues.append(f"{path}.type: unknown block type `{btype}` (not in blocks/index.md)")
    if "css_variables" in block:
        validate_css_variables(block["css_variables"], path, issues)
    if "src" in block:
        validate_url(block["src"], "src", path, issues)
    if "_property_overrides" in block:
        validate_property_overrides(block["_property_overrides"], path, issues)
    # Recurse into nested content (container / columns)
    if isinstance(block.get("content"), list):
        for i, child in enumerate(block["content"]):
            validate_block(child, f"{path}.content[{i}]", issues, known_types)
    # options arrays
    for k in ("options",):
        if k in block and isinstance(block[k], list):
            for i, opt in enumerate(block[k]):
                if isinstance(opt, dict) and "image" in opt:
                    validate_url(opt["image"], f"{k}[{i}].image", path, issues)
    return btype


def validate_screen(screen, idx, issues, known_types, seen_ids):
    path = f"screens[{idx}]"
    if not isinstance(screen, dict):
        issues.append(f"{path}: must be an object")
        return
    sid = screen.get("id")
    if not isinstance(sid, str) or not sid:
        issues.append(f"{path}.id: missing or empty")
    else:
        if sid in seen_ids:
            issues.append(f"{path}.id: duplicate `{sid}` (also used at screens[{seen_ids[sid]}])")
        seen_ids[sid] = idx
        path = f"screens[{sid}]"

    content = screen.get("content")
    if not isinstance(content, list):
        issues.append(f"{path}.content: missing or not an array")
        return

    validate_url(screen.get("background_image"), "background_image", path, issues)

    has_terminal = False
    for i, block in enumerate(content):
        btype = validate_block(block, f"{path}.content[{i}]", issues, known_types)
        if btype in TERMINAL_BLOCKS:
            has_terminal = True
    if not has_terminal:
        issues.append(f"{path}: no terminal block (button/options/input) — user can't advance")


def main() -> int:
    if len(sys.argv) > 1:
        source = Path(sys.argv[1])
        if not source.exists():
            print(f"Error: {source} not found", file=sys.stderr)
            return 1
        raw = source.read_text()
        label = str(source)
    else:
        raw = sys.stdin.read()
        label = "<stdin>"

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"{label}: invalid JSON — {e}", file=sys.stderr)
        return 1

    issues: list[str] = []

    if not isinstance(data, list):
        issues.append("top-level: expected an array of screens")
    elif not data:
        issues.append("top-level: quiz has no screens")
    else:
        known = load_known_types()
        if not known:
            print("warning: blocks/index.md missing — skipping block-type checks", file=sys.stderr)
        seen_ids: dict[str, int] = {}
        for i, screen in enumerate(data):
            validate_screen(screen, i, issues, known, seen_ids)

    if issues:
        print(f"{label}: {len(issues)} issue(s)", file=sys.stderr)
        for msg in issues:
            print(f"  - {msg}", file=sys.stderr)
        return 1

    n = len(data) if isinstance(data, list) else 0
    print(f"{label}: OK ({n} screen(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
