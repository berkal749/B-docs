# B-docs Flashcards (Anki + FSRS)

Atomic spaced-repetition flashcards generated directly from the markdown notes in this repo, bundled with the SVG diagrams for offline study on **Anki Desktop** and **AnkiDroid (Android)** via **AnkiWeb**.

## Files

- `cards/*.jsonl` — source flashcards grouped by topic (stable `id`, hierarchical `deck`, `front`, `back`, optional `svg`, `source`, `tags`).
- `state.json` — SHA-256 hashes of every processed `.md` file so updates only touch new/changed notes.
- `build_anki.py` — validates cards and builds `dist/b-docs.apkg` (with embedded SVGs and deterministic GUIDs) plus `dist/b-docs.tsv`.
- `dist/b-docs.apkg` — ready-to-import Anki deck package.

## One-time setup (Phone + Laptop)

1. **Create a free AnkiWeb account** at <https://ankiweb.net>.
2. **Import the deck**
   - *Desktop:* open Anki Desktop → **File → Import** → select `flashcards/dist/b-docs.apkg`.
   - *Android:* install **AnkiDroid** (free, open-source) and tap `b-docs.apkg` (or sync from Desktop via AnkiWeb).
3. **Enable FSRS & set sustainable daily caps** (Deck gear icon → **Options** on the parent `B-docs` deck):
   - **FSRS:** ON
   - **Desired retention:** `0.90`
   - **New cards/day:** `8` (or `5–10` so you don't get buried in week 2)
   - **Maximum reviews/day:** `30`
   - Apply options to all subdecks (`B-docs::Cloud`, `Databases`, `Design Patterns`, `Math`, `System Design`).
4. **Sync both devices** with your AnkiWeb account.
5. **Turn on Android reminders:** AnkiDroid → **Settings → Notifications** → set a daily reminder time.

Once synced, your phone reviews and reminders work **100% offline even when your laptop is shut down**.

## Updating cards without losing review history

Every card has a deterministic Anki GUID derived from its `id` in `cards/*.jsonl`. When you re-import an updated `dist/b-docs.apkg`:
- Existing cards update their text/diagram **in place**.
- Your FSRS intervals and review history are **preserved**.
- Only brand-new cards enter your New queue.

## Commands

```bash
# Check which markdown notes changed since last sync
python3 flashcards/build_anki.py --diff-state

# Validate all cards
python3 flashcards/build_anki.py --check

# Rebuild dist/b-docs.apkg and dist/b-docs.tsv
uv run flashcards/build_anki.py

# Rebuild AND auto-import into running Anki Desktop via AnkiConnect + trigger AnkiWeb sync
uv run flashcards/build_anki.py --sync-ankiconnect

# Update state.json after processing new/changed notes
python3 flashcards/build_anki.py --update-state
```

## Optional: Zero-click laptop imports (AnkiConnect)

1. In Anki Desktop: **Tools → Add-ons → Get Add-ons…** and enter code **`2055492159`**.
2. Restart Anki Desktop.
3. Whenever the daily 8 PM task runs while Anki Desktop is open, `--sync-ankiconnect` automatically imports updated `b-docs.apkg` (preserving all FSRS history) and triggers an AnkiWeb sync to your phone.

## Card quality rules

- Keep every card **atomic** (one concept per card, short front, crisp back).
- Never change an existing card's `id` unless you intentionally want a new card in Anki.
- Link every card back to its exact `source` file and section heading.
- Reuse the repo's `.svg` diagrams in `svg` when a visual makes recall faster.
