#!/usr/bin/env python3
"""Verifică fișierele text din biblioteca Micul Creștin Ortodox."""

from __future__ import annotations

import argparse
import json
import sys
import unicodedata
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", default="audio/manifest.json")
    args = parser.parse_args()

    manifest_path = Path(args.manifest).resolve()
    root = manifest_path.parent.parent
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"EROARE: nu pot citi manifestul: {exc}", file=sys.stderr)
        return 2

    if not isinstance(data, dict) or not isinstance(data.get("materials"), list):
        print("EROARE: manifestul trebuie să conțină lista materials.", file=sys.stderr)
        return 2

    errors: list[str] = []
    warnings: list[str] = []
    checked = 0

    for index, material in enumerate(data["materials"]):
        label = f"materials[{index}]"
        if not isinstance(material, dict):
            errors.append(f"{label}: intrarea nu este un obiect JSON")
            continue

        relative = material.get("text_file")
        if not isinstance(relative, str) or not relative.strip():
            errors.append(f"{label}: text_file lipsește sau este gol")
            continue

        candidate = Path(relative)
        if candidate.is_absolute():
            errors.append(f"{label}: calea trebuie să fie relativă: {relative}")
            continue

        path = (root / candidate).resolve()
        try:
            path.relative_to(root)
        except ValueError:
            errors.append(f"{label}: calea iese din directorul proiectului: {relative}")
            continue

        try:
            raw = path.read_bytes()
        except OSError:
            errors.append(f"{label}: fișier text inexistent sau inaccesibil: {relative}")
            continue

        try:
            text = raw.decode("utf-8-sig", errors="strict")
        except UnicodeDecodeError as exc:
            errors.append(
                f"{label}: fișierul nu este UTF-8 valid ({relative}, octet {exc.start})"
            )
            continue

        checked += 1
        if not text.strip():
            errors.append(f"{label}: textul este gol: {relative}")
            continue
        if "\ufffd" in text:
            errors.append(f"{label}: conține caracterul de înlocuire U+FFFD: {relative}")
        if "\x00" in text:
            errors.append(f"{label}: conține caracter NUL: {relative}")
        if unicodedata.normalize("NFC", text) != text:
            warnings.append(
                f"{relative}: caracterele Unicode nu sunt normalizate NFC; "
                "verificați diacriticele înainte de generarea audio"
            )

        words = len(text.split())
        if words < 3:
            warnings.append(f"{relative}: text foarte scurt ({words} cuvinte)")

    for warning in warnings:
        print(f"ATENȚIE: {warning}")
    for error in errors:
        print(f"EROARE: {error}", file=sys.stderr)

    if errors:
        print(
            f"Verificare texte eșuată: {len(errors)} problemă/probleme, "
            f"{checked} fișier(e) citit(e).",
            file=sys.stderr,
        )
        return 1

    print(
        f"Verificare texte reușită: {checked} fișier(e) UTF-8 citit(e), "
        f"{len(warnings)} avertisment(e)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
