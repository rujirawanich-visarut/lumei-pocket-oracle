#!/usr/bin/env python3
"""Pack Tarot card WebP images into a single self-contained offline HTML file.

Reads `index.html` and embeds every `.webp` found under `assets/cards/`
(`back.webp`, `00_*.webp`..`77_*.webp`, and optional `suits/*.webp`) as
base64 `data:image/webp;base64,...` URIs inside `window.CUSTOM_CARD_ART`.

Zero external dependencies (Python 3 standard library only).
"""

import argparse
import base64
import json
import re
from pathlib import Path

MARKER = "<!-- CARD_ART_BUNDLE -->"


def collect_card_art(cards_dir: Path) -> tuple[dict[str, str], int]:
    art: dict[str, str] = {}
    total_raw = 0

    for path in sorted(cards_dir.glob("*.webp")):
        low = path.name.lower()
        key = None
        if low == "back.webp":
            key = "back"
        else:
            m = re.match(r"^(\d{2})(?:[\s_.-]|\.webp$)", path.name)
            if m:
                key = m.group(1)
        if not key:
            continue
        raw = path.read_bytes()
        total_raw += len(raw)
        art[key] = "data:image/webp;base64," + base64.b64encode(raw).decode("ascii")

    suits_dir = cards_dir / "suits"
    if suits_dir.is_dir():
        for suit in ("wands", "cups", "swords", "pentacles"):
            sp = suits_dir / f"{suit}.webp"
            if sp.is_file():
                raw = sp.read_bytes()
                total_raw += len(raw)
                art[f"suit_{suit}"] = "data:image/webp;base64," + base64.b64encode(raw).decode("ascii")

    host_art = cards_dir.parent / "lumei-oracle.webp"
    if host_art.is_file():
        raw = host_art.read_bytes()
        total_raw += len(raw)
        art["oracle_host"] = "data:image/webp;base64," + base64.b64encode(raw).decode("ascii")

    return art, total_raw


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Pack WebP Tarot cards into a single offline HTML file.")
    parser.add_argument("--src", type=Path, default=repo_root / "index.html", help="Source HTML path")
    parser.add_argument("--cards", type=Path, default=repo_root / "assets" / "cards", help="Cards WebP directory")
    parser.add_argument(
        "--out",
        type=Path,
        default=repo_root / "dist" / "lumei-pocket-oracle-illustrated.html",
        help="Output packed HTML path",
    )
    args = parser.parse_args()

    html = args.src.read_text(encoding="utf-8")
    art, total_raw = collect_card_art(args.cards)
    if not art:
        raise SystemExit(f"No .webp card images found in {args.cards}")

    payload = json.dumps(art, separators=(",", ":"), ensure_ascii=True)
    # Guard against accidental closing script tag sequences
    payload = payload.replace("</", "<\\/")
    injection = f"<script>window.CUSTOM_CARD_ART={payload};</script>"

    if MARKER in html:
        packed = html.replace(MARKER, injection, 1)
    elif "<script>" in html:
        packed = html.replace("<script>", injection + "\n<script>", 1)
    else:
        raise SystemExit(f"Could not find {MARKER} or <script> in {args.src}")

    fan_art = args.cards.parent / "oracle_fan.webp"
    fan_embedded = False
    if fan_art.is_file() and 'src="assets/oracle_fan.webp"' in packed:
        fan_raw = fan_art.read_bytes()
        total_raw += len(fan_raw)
        fan_uri = "data:image/webp;base64," + base64.b64encode(fan_raw).decode("ascii")
        packed = packed.replace('src="assets/oracle_fan.webp"', f'src="{fan_uri}"', 1)
        fan_embedded = True

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(packed, encoding="utf-8")

    missing = [f"{i:02d}" for i in range(78) if f"{i:02d}" not in art]
    print(f"Packed {len(art) + (1 if fan_embedded else 0)} images ({total_raw / 1024 / 1024:.2f} MB raw WebP)")
    print(f"  has back   : {'back' in art}")
    print(f"  has fan    : {fan_embedded}")
    print(f"  missing 00-77: {len(missing)}" + (f" {missing}" if missing else ""))
    print(f"  output     : {args.out} ({args.out.stat().st_size / 1024 / 1024:.2f} MB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
