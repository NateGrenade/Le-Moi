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
- **{{user}} is [[Damian]].** His fixed facts (ex-Axiom, the splice program, Kiriana) go in a SillyTavern persona and a lorebook entry, so the world knows them. The narrator still never decides what Damian says or does. Side effects of his grafts can be described as sensations happening *to* him, but never as his choices.
- Every card obeys [[Content Lines]].

## The first card (v0.1, December 2026)
- **Source:** `Cards/card_text.py` (narrator prompt, primer, openers) and `Cards/lore_text.py` (lorebook and persona). `python3 Cards/build.py` builds into `Cards/out/`; `--install` copies into SillyTavern without overwriting anything.
- **Editing surface: SillyTavern.** After the first install, tweak the card, lorebook and persona in SillyTavern. `--install --update` replaces the card and lorebook from these sources and **discards edits made in SillyTavern**, so use it only for a deliberate full rebuild. The persona and its avatar are never touched again.
- **Installed:** `characters/Le Moi.png`, `worlds/Le Moi.json`, and the persona **Damian**, linked to the card so it's selected automatically.
- **Openers:** the Vasseur Job (main), A Quiet Morning (side), and The Hunter (chapter 3).
- **Spoilers:** lorebook entries titled `[SPOILER]` are disabled. Enable one when the story reaches that reveal.
- **Placeholders in the card (proposal, not canon yet):** Damian's graft from Kiriana is her **reaction speed**; Madelle is **29**; **the Doc** is the Mosaïque geneticist who left with Damian; the safehouse is above **a shuttered printworks**; the gala is at the **Hôtel Lazare**, hosted by the **Fondation Millanos**; **Minister Aubert** brings Berta as his detail; Berta is graded **Myth**.
