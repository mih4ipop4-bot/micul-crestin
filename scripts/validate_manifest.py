#!/usr/bin/env python3
"""Validate the Micul Creștin Ortodox audio catalog using only Python's standard library."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ALLOWED_STATUSES = {"draft", "generated", "reviewed", "approved"}
ALLOWED_CATEGORIES = {
    "rugaciuni",
    "povestiri",
    "cateheza",
    "indrumari",
    "colinde",
    "sunete",
}
AUDIO_FORMATS = {"wav", "mp3", "flac", "ogg"}
REQUIRED_APPROVED = {
    "audio_file",
    "voice",
    "audio_format",
    "sample_rate_hz",
    "channels",
    "bit_depth",
    "duration_seconds",
    "source",
    "license",
    "reviewed_at",
}


def fail(message: str) -> None:
    print(f"EROARE: {message}", file=sys.stderr)


def safe_repo_file(root: Path, relative: str, label: str, errors: list[str]) -> None:
    candidate = Path(relative)
    if candidate.is_absolute():
        errors.append(f"{label}: calea trebuie să fie relativă: {relative}")
        return
    resolved = (root / candidate).resolve()
    try:
        resolved.relative_to(root.resolve())
    except ValueError:
        errors.append(f"{label}: calea iese din directorul proiectului: {relative}")
        return
    if not resolved.is_file():
        errors.append(f"{label}: fișier inexistent: {relative}")


def validate(manifest_path: Path) -> int:
    root = manifest_path.resolve().parent.parent
    errors: list[str] = []

    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        fail(f"manifestul nu există: {manifest_path}")
        return 2
    except json.JSONDecodeError as exc:
        fail(f"JSON invalid la linia {exc.lineno}, coloana {exc.colno}: {exc.msg}")
        return 2

    if not isinstance(data, dict):
        fail("rădăcina manifestului trebuie să fie un obiect JSON")
        return 2

    for key in ("schema_version", "catalog_id", "title", "language", "default_voice"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            errors.append(f"câmp obligatoriu lipsă sau gol: {key}")

    defaults = data.get("audio_defaults")
    if not isinstance(defaults, dict):
        errors.append("audio_defaults trebuie să fie un obiect")
    else:
        if defaults.get("format") not in AUDIO_FORMATS:
            errors.append("audio_defaults.format nu este acceptat")
        if not isinstance(defaults.get("sample_rate_hz"), int) or defaults["sample_rate_hz"] < 8000:
            errors.append("audio_defaults.sample_rate_hz trebuie să fie un întreg >= 8000")
        if defaults.get("channels") not in (1, 2):
            errors.append("audio_defaults.channels trebuie să fie 1 sau 2")
        if defaults.get("bit_depth") not in (8, 16, 24, 32):
            errors.append("audio_defaults.bit_depth trebuie să fie 8, 16, 24 sau 32")

    categories = data.get("categories")
    if not isinstance(categories, list) or not set(categories).issubset(ALLOWED_CATEGORIES):
        errors.append("categories trebuie să conțină numai categoriile documentate")

    materials = data.get("materials")
    if not isinstance(materials, list):
        errors.append("materials trebuie să fie o listă")
        materials = []

    seen_ids: set[str] = set()
    for index, item in enumerate(materials):
        prefix = f"materials[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} trebuie să fie un obiect")
            continue

        material_id = item.get("id")
        if not isinstance(material_id, str) or not material_id.strip():
            errors.append(f"{prefix}.id lipsește sau este gol")
        elif material_id in seen_ids:
            errors.append(f"identificator duplicat: {material_id}")
        else:
            seen_ids.add(material_id)

        for key in ("title", "category", "language", "text_file"):
            if not isinstance(item.get(key), str) or not item[key].strip():
                errors.append(f"{prefix}.{key} lipsește sau este gol")

        if item.get("category") not in ALLOWED_CATEGORIES:
            errors.append(f"{prefix}.category nu este o categorie acceptată")

        status = item.get("status")
        if status not in ALLOWED_STATUSES:
            errors.append(f"{prefix}.status trebuie să fie una dintre: {', '.join(sorted(ALLOWED_STATUSES))}")

        text_file = item.get("text_file")
        if isinstance(text_file, str) and text_file.strip():
            safe_repo_file(root, text_file, f"{prefix}.text_file", errors)

        audio_file = item.get("audio_file")
        if audio_file is not None:
            if not isinstance(audio_file, str) or not audio_file.strip():
                errors.append(f"{prefix}.audio_file trebuie să fie o cale sau null")
            else:
                safe_repo_file(root, audio_file, f"{prefix}.audio_file", errors)

        if status in {"generated", "reviewed", "approved"} and not audio_file:
            errors.append(f"{prefix}: statusul {status} necesită audio_file")

        if status == "approved":
            for key in REQUIRED_APPROVED:
                value = item.get(key)
                if value is None or (isinstance(value, str) and not value.strip()):
                    errors.append(f"{prefix}: materialul aprobat necesită câmpul {key}")
            if item.get("audio_format") not in AUDIO_FORMATS:
                errors.append(f"{prefix}.audio_format nu este acceptat")
            if item.get("channels") not in (1, 2):
                errors.append(f"{prefix}.channels trebuie să fie 1 sau 2")
            if not isinstance(item.get("sample_rate_hz"), int) or item["sample_rate_hz"] < 8000:
                errors.append(f"{prefix}.sample_rate_hz trebuie să fie un întreg >= 8000")
            if not isinstance(item.get("bit_depth"), int) or item["bit_depth"] not in (8, 16, 24, 32):
                errors.append(f"{prefix}.bit_depth nu este acceptat")
            if not isinstance(item.get("duration_seconds"), (int, float)) or item["duration_seconds"] <= 0:
                errors.append(f"{prefix}.duration_seconds trebuie să fie pozitiv")

    if errors:
        for error in errors:
            fail(error)
        print(f"Manifest invalid: {len(errors)} problemă/probleme.", file=sys.stderr)
        return 1

    print(f"Manifest valid: {len(materials)} material(e), {len(seen_ids)} identificator(i) unic(i).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        default="audio/manifest.json",
        help="Calea către manifest (implicit: audio/manifest.json)",
    )
    args = parser.parse_args()
    return validate(Path(args.manifest))


if __name__ == "__main__":
    raise SystemExit(main())
