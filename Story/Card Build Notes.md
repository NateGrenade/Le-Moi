---
status: provisional
description: "How this vault is distilled into SillyTavern cards and lorebooks"
---
# Card Build Notes

- **Target model:** a local Gemma 31B on a custom endpoint, with a 25% world-info budget. Keep instructions short and direct.
- **Lorebook layout:**
  - A small **always-on core**: the setting, factions, ranks, the Truce rules and the narrator voice.
  - **Broad-keyword entries** for characters, places and concepts.
  - **Narrow-keyword entries** for twists ([[Ariane]], [[Madelle]]'s secret, the Axiom's long game), so the narrator can't spoil them early. Openers set after a reveal state it in their own *Previously…*.
- **Files:** new files only, under `~/SillyTavern/data/default-user/`. Never overwrite the source cards.
- **Format:** import as a JSON card with no source images.
- Every card obeys [[Content Lines]].
