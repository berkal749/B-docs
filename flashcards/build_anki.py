#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "genanki>=0.13.1",
# ]
# ///
"""Build B-docs Anki package (.apkg) and TSV backup from flashcards/cards/*.jsonl.

Usage:
    uv run flashcards/build_anki.py                 # validate + build dist/b-docs.apkg & .tsv
    uv run flashcards/build_anki.py --sync-ankiconnect  # also auto-import into Anki Desktop via AnkiConnect
    uv run flashcards/build_anki.py --check             # validate cards without writing outputs
    uv run flashcards/build_anki.py --diff-state        # show new/changed/removed .md files vs state.json
    uv run flashcards/build_anki.py --update-state      # refresh flashcards/state.json hashes
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import os
import re
import shutil
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
FLASHCARDS_DIR = REPO_ROOT / "flashcards"
CARDS_DIR = FLASHCARDS_DIR / "cards"
DIST_DIR = FLASHCARDS_DIR / "dist"
STATE_PATH = FLASHCARDS_DIR / "state.json"

MODEL_ID = 1842619037  # fixed forever so Anki updates note templates in place
MODEL_NAME = "B-docs Atomic Card"

REQUIRED_FIELDS = ("id", "deck", "front", "back", "source")

CARD_CSS = """\
.card {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, Arial, sans-serif;
  font-size: 17px;
  line-height: 1.55;
  color: #18181b;
  background-color: #f4f4f5;
  margin: 0;
  padding: 20px 16px;
}

.nightMode .card,
.night_mode .card {
  color: #f4f4f5;
  background-color: #121215;
}

.card-shell {
  max-width: 680px;
  margin: 0 auto;
  background: #ffffff;
  border: 1px solid #e4e4e7;
  border-radius: 14px;
  padding: 22px 24px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.04);
  text-align: left;
}

.nightMode .card-shell,
.night_mode .card-shell {
  background: #1c1c21;
  border-color: #2e2e36;
  box-shadow: 0 2px 14px rgba(0, 0, 0, 0.35);
}

.meta-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  margin-bottom: 14px;
}

.topic-badge {
  display: inline-block;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  padding: 4px 10px;
  border-radius: 999px;
  background: #eef2ff;
  color: #3730a3;
}

.nightMode .topic-badge,
.night_mode .topic-badge {
  background: #272745;
  color: #c7d2fe;
}

.front-text {
  font-size: 19px;
  font-weight: 600;
  line-height: 1.45;
}

.divider {
  border: 0;
  border-top: 1px solid #e4e4e7;
  margin: 18px 0;
}

.nightMode .divider,
.night_mode .divider {
  border-top-color: #32323b;
}

.answer-label {
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #10b981;
  margin-bottom: 8px;
}

.back-text {
  font-size: 16.5px;
  line-height: 1.6;
}

.back-text ul,
.back-text ol {
  margin: 8px 0;
  padding-left: 22px;
}

.back-text li {
  margin: 4px 0;
}

.front-text code,
.back-text code {
  font-family: "JetBrains Mono", "Fira Code", ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.88em;
  background: #f4f4f5;
  color: #be123c;
  padding: 1px 6px;
  border-radius: 5px;
}

.nightMode .front-text code,
.nightMode .back-text code,
.night_mode .front-text code,
.night_mode .back-text code {
  background: #2a2a32;
  color: #fda4af;
}

.diagram-box {
  margin-top: 16px;
  background: #fbfbfd;
  border: 1px solid #e4e4e7;
  border-radius: 10px;
  padding: 10px;
  text-align: center;
}

.diagram-box img {
  max-width: 100%;
  height: auto;
  display: block;
  margin: 0 auto;
  border-radius: 6px;
}

.source-footer {
  margin-top: 16px;
  padding-top: 10px;
  border-top: 1px dashed #e4e4e7;
  font-size: 12px;
  color: #71717a;
  word-break: break-word;
}

.nightMode .source-footer,
.night_mode .source-footer {
  border-top-color: #32323b;
  color: #a1a1aa;
}

.source-footer code {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 11.5px;
}

.hint-text {
  margin-top: 14px;
  font-size: 12px;
  color: #a1a1aa;
}
"""

QFMT = """\
<div class="card-shell">
  <div class="meta-row">
    <span class="topic-badge">{{Topic}}</span>
  </div>
  <div class="front-text">{{Front}}</div>
  <div class="hint-text">Recall the answer first, then reveal.</div>
</div>
"""

AFMT = """\
<div class="card-shell">
  <div class="meta-row">
    <span class="topic-badge">{{Topic}}</span>
  </div>
  <div class="front-text">{{Front}}</div>
  <hr class="divider" id="answer">
  <div class="answer-label">Answer</div>
  <div class="back-text">{{Back}}</div>
  {{#Diagram}}
  <div class="diagram-box">{{Diagram}}</div>
  {{/Diagram}}
  <div class="source-footer">Source: <code>{{Source}}</code></div>
</div>
"""


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def deck_id_for(deck_name: str) -> int:
    digest = hashlib.sha256(f"b-docs-deck::{deck_name}".encode("utf-8")).digest()
    return int.from_bytes(digest[:4], "big") & 0x7FFFFFFF or 1


def flat_media_name(rel_svg: str) -> str:
    clean = re.sub(r"[^a-zA-Z0-9._-]+", "_", rel_svg.strip().lstrip("/"))
    return f"bdocs_{clean}"


def discover_source_docs() -> dict[str, str]:
    docs: dict[str, str] = {}
    for md in sorted(REPO_ROOT.rglob("*.md")):
        rel = md.relative_to(REPO_ROOT).as_posix()
        if rel.startswith((".git/", "flashcards/", ".github/")):
            continue
        docs[rel] = sha256_file(md)
    return docs


def load_state() -> dict[str, str]:
    if not STATE_PATH.exists():
        return {}
    data = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    return dict(data.get("files", {}))


def save_state(docs: dict[str, str]) -> None:
    payload = {
        "schemaVersion": 1,
        "files": dict(sorted(docs.items())),
    }
    STATE_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def diff_state() -> int:
    current = discover_source_docs()
    previous = load_state()

    added = sorted(k for k in current if k not in previous)
    modified = sorted(k for k in current if k in previous and current[k] != previous[k])
    removed = sorted(k for k in previous if k not in current)

    result = {
        "added": added,
        "modified": modified,
        "removed": removed,
        "unchanged_count": len(current) - len(added) - len(modified),
    }
    print(json.dumps(result, indent=2))
    return 0


def load_and_validate_cards() -> list[dict[str, Any]]:
    if not CARDS_DIR.exists():
        raise SystemExit(f"ERROR: cards directory not found: {CARDS_DIR}")

    jsonl_files = sorted(CARDS_DIR.glob("*.jsonl"))
    if not jsonl_files:
        raise SystemExit(f"ERROR: no .jsonl files found in {CARDS_DIR}")

    cards: list[dict[str, Any]] = []
    seen_ids: dict[str, str] = {}
    errors: list[str] = []

    for path in jsonl_files:
        rel_file = path.relative_to(REPO_ROOT).as_posix()
        for lineno, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            line = raw_line.strip()
            if not line:
                continue
            try:
                card = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"{rel_file}:{lineno}: invalid JSON ({exc})")
                continue

            if not isinstance(card, dict):
                errors.append(f"{rel_file}:{lineno}: card entry must be a JSON object")
                continue

            for field in REQUIRED_FIELDS:
                val = card.get(field)
                if not isinstance(val, str) or not val.strip():
                    errors.append(f"{rel_file}:{lineno}: missing or empty '{field}'")

            card_id = str(card.get("id", "")).strip()
            if card_id:
                if not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,80}", card_id):
                    errors.append(
                        f"{rel_file}:{lineno}: invalid id '{card_id}' (use lowercase letters, digits, hyphens)"
                    )
                if card_id in seen_ids:
                    errors.append(
                        f"{rel_file}:{lineno}: duplicate id '{card_id}' (already in {seen_ids[card_id]})"
                    )
                seen_ids[card_id] = f"{rel_file}:{lineno}"

            source = str(card.get("source", "")).strip()
            if source:
                source_file = source.split("#", 1)[0]
                if not (REPO_ROOT / source_file).is_file():
                    errors.append(f"{rel_file}:{lineno}: source file does not exist: {source_file}")

            svg = card.get("svg")
            if svg is not None:
                if not isinstance(svg, str) or not svg.strip():
                    errors.append(f"{rel_file}:{lineno}: 'svg' must be a non-empty string if present")
                elif not (REPO_ROOT / svg).is_file():
                    errors.append(f"{rel_file}:{lineno}: svg asset does not exist: {svg}")

            tags = card.get("tags", [])
            if not isinstance(tags, list) or not all(isinstance(t, str) and t.strip() for t in tags):
                errors.append(f"{rel_file}:{lineno}: 'tags' must be a list of non-empty strings")

            cards.append(card)

    if errors:
        print("Validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        raise SystemExit(1)

    return cards


def sanitize_tag(tag: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_:.-]+", "-", tag.strip().lower()).strip("-")


def topic_from_deck(deck_name: str) -> str:
    parts = [p.strip() for p in deck_name.split("::") if p.strip()]
    return parts[-1] if parts else deck_name


def build_outputs(cards: list[dict[str, Any]]) -> tuple[Path, Path, int]:
    import genanki  # imported here so --diff-state/--update-state/--check work without genanki

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    apkg_path = DIST_DIR / "b-docs.apkg"
    tsv_path = DIST_DIR / "b-docs.tsv"

    model = genanki.Model(
        MODEL_ID,
        MODEL_NAME,
        fields=[
            {"name": "Id"},
            {"name": "Topic"},
            {"name": "Front"},
            {"name": "Back"},
            {"name": "Diagram"},
            {"name": "Source"},
        ],
        templates=[
            {
                "name": "Active Recall",
                "qfmt": QFMT,
                "afmt": AFMT,
            }
        ],
        css=CARD_CSS,
    )

    decks: dict[str, Any] = {}
    media_map: dict[str, str] = {}  # flat filename -> source absolute path

    with tempfile.TemporaryDirectory(prefix="bdocs_anki_media_") as tmpdir:
        tmp_path = Path(tmpdir)

        for card in cards:
            deck_name = card["deck"].strip()
            if deck_name not in decks:
                decks[deck_name] = genanki.Deck(deck_id_for(deck_name), deck_name)

            diagram_html = ""
            svg_rel = card.get("svg")
            if svg_rel:
                media_name = flat_media_name(svg_rel)
                if media_name not in media_map:
                    src = REPO_ROOT / svg_rel
                    dst = tmp_path / media_name
                    shutil.copy2(src, dst)
                    media_map[media_name] = str(dst)
                diagram_html = f'<img src="{html.escape(media_name)}" alt="diagram">'

            raw_tags = ["b-docs", *[sanitize_tag(t) for t in card.get("tags", [])]]
            tags = sorted({t for t in raw_tags if t})

            guid = genanki.guid_for("b-docs", card["id"].strip())
            note = genanki.Note(
                model=model,
                fields=[
                    card["id"].strip(),
                    topic_from_deck(deck_name),
                    card["front"].strip(),
                    card["back"].strip(),
                    diagram_html,
                    html.escape(card["source"].strip()),
                ],
                tags=tags,
                guid=guid,
            )
            decks[deck_name].add_note(note)

        ordered_decks = [decks[name] for name in sorted(decks)]
        package = genanki.Package(ordered_decks)
        package.media_files = [media_map[name] for name in sorted(media_map)]
        package.write_to_file(str(apkg_path))

    # Write deterministic TSV backup (single-line fields)
    with tsv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(["id", "deck", "front", "back", "svg", "source", "tags"])
        for card in sorted(cards, key=lambda c: (c["deck"], c["id"])):
            writer.writerow(
                [
                    card["id"].strip(),
                    card["deck"].strip(),
                    card["front"].strip().replace("\n", " "),
                    card["back"].strip().replace("\n", " "),
                    (card.get("svg") or "").strip(),
                    card["source"].strip(),
                    " ".join(sorted({sanitize_tag(t) for t in card.get("tags", []) if t.strip()})),
                ]
            )

    return apkg_path, tsv_path, len(media_map)


def ankiconnect_call(action: str, url: str = "http://127.0.0.1:8765", **params: Any) -> Any:
    payload = json.dumps({"action": action, "version": 6, "params": params}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if data.get("error"):
        raise RuntimeError(f"AnkiConnect error on '{action}': {data['error']}")
    return data.get("result")


def sync_ankiconnect(apkg_path: Path, url: str = "http://127.0.0.1:8765") -> bool:
    """Import b-docs.apkg into a running Anki Desktop instance with AnkiConnect."""
    try:
        ankiconnect_call("version", url=url)
    except (urllib.error.URLError, TimeoutError, OSError):
        print("AnkiConnect not reachable at 127.0.0.1:8765 (Anki Desktop closed or add-on missing); skipped auto-import.")
        return False

    ankiconnect_call("importPackage", url=url, path=str(apkg_path.resolve()))
    print(f"AnkiConnect: imported {apkg_path.relative_to(REPO_ROOT)}")
    try:
        ankiconnect_call("sync", url=url)
        print("AnkiConnect: triggered AnkiWeb sync.")
    except Exception as exc:
        print(f"AnkiConnect: import succeeded, AnkiWeb sync skipped ({exc}).")
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build B-docs Anki package (.apkg)")
    parser.add_argument("--check", action="store_true", help="Validate cards without writing outputs")
    parser.add_argument("--diff-state", action="store_true", help="Show changed .md files vs state.json")
    parser.add_argument("--update-state", action="store_true", help="Update state.json SHA-256 hashes")
    parser.add_argument(
        "--sync-ankiconnect",
        action="store_true",
        help="After building, import b-docs.apkg into Anki Desktop via AnkiConnect (if running)",
    )
    args = parser.parse_args(argv)

    if args.diff_state:
        return diff_state()

    if args.update_state:
        docs = discover_source_docs()
        save_state(docs)
        print(f"Updated {STATE_PATH.relative_to(REPO_ROOT)} with {len(docs)} markdown files.")
        return 0

    cards = load_and_validate_cards()
    by_deck: dict[str, int] = {}
    for c in cards:
        by_deck[c["deck"]] = by_deck.get(c["deck"], 0) + 1

    if args.check:
        print(f"OK: {len(cards)} valid cards across {len(by_deck)} decks.")
        for deck, count in sorted(by_deck.items()):
            print(f"  - {deck}: {count}")
        return 0

    apkg_path, tsv_path, media_count = build_outputs(cards)
    print(f"Built {len(cards)} cards across {len(by_deck)} decks ({media_count} SVG assets):")
    for deck, count in sorted(by_deck.items()):
        print(f"  - {deck}: {count}")
    print(f"  APKG: {apkg_path.relative_to(REPO_ROOT)} ({apkg_path.stat().st_size:,} bytes)")
    print(f"  TSV:  {tsv_path.relative_to(REPO_ROOT)} ({tsv_path.stat().st_size:,} bytes)")
    if args.sync_ankiconnect:
        sync_ankiconnect(apkg_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
