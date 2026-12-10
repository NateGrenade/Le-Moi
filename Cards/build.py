#!/usr/bin/env python3
"""Build the Le Moi SillyTavern card, lorebook and persona avatar from card_text.py and lore_text.py.

    python3 build.py            # build into ./out and run the spoiler checks
    python3 build.py --install  # also copy into ~/SillyTavern/data/default-user (never overwrites existing files)
    python3 build.py --install --update  # replace the installed card and lorebook (discards edits made in SillyTavern)
"""
import base64, json, pathlib, re, shutil, struct, sys, time, zlib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import card_text as C, lore_text as L

OUT = HERE / "out"
ST = pathlib.Path.home() / "SillyTavern/data/default-user"
CARD_FILE = "Le Moi.png"
WORLD_NAME = "Le Moi"
PERSONA_AVATAR = "Damian (Le Moi).png"


# ---------- placeholder PNGs (generated, no source art) ----------
def png(w, h, pixel, text_chunks=()):
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        for x in range(w):
            raw += bytes(pixel(x, y, w, h))
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    body = chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
    for k, v in text_chunks:
        body += chunk(b"tEXt", k.encode("latin-1") + b"\0" + v.encode("latin-1"))
    body += chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")
    return b"\x89PNG\r\n\x1a\n" + body

def card_pixel(x, y, w, h):
    # Night blue to near-black, with one thin gold line a third of the way down.
    t = y / h
    if abs(y - h // 3) < 2 and w * 0.2 < x < w * 0.8:
        return (212, 160, 23)
    return (int(18 - 10 * t), int(22 - 12 * t), int(40 - 26 * t))

def persona_pixel(x, y, w, h):
    t = y / h
    return (int(40 - 20 * t), int(36 - 18 * t), int(34 - 16 * t))


# ---------- card ----------
def card_data():
    return {
        "name": C.NAME,
        "description": C.DESCRIPTION,
        "personality": C.PERSONALITY,
        "scenario": C.SCENARIO,
        "first_mes": C.FIRST_MES,
        "mes_example": C.MES_EXAMPLE,
        "creator_notes": C.CREATOR_NOTES,
        "system_prompt": C.SYSTEM_PROMPT,
        "post_history_instructions": C.POST_HISTORY,
        "alternate_greetings": C.ALT_GREETINGS,
        "tags": C.TAGS,
        "creator": C.CREATOR,
        "character_version": C.VERSION,
        "extensions": {"talkativeness": "0.5", "fav": False, "world": WORLD_NAME,
                        "depth_prompt": {"prompt": "", "depth": 4, "role": "system"}},
        "group_only_greetings": [],
    }

def card_json(spec):
    d = card_data()
    top = {k: d[k] for k in ("name", "description", "personality", "scenario", "first_mes", "mes_example")}
    top.update({"creatorcomment": d["creator_notes"], "avatar": "none", "talkativeness": "0.5", "fav": False,
                "tags": d["tags"], "create_date": time.strftime("%Y-%m-%dT%H:%M:%S")})
    if spec == "v3":
        return {"spec": "chara_card_v3", "spec_version": "3.0", "data": d, **top}
    d2 = dict(d); d2.pop("group_only_greetings")
    return {"spec": "chara_card_v2", "spec_version": "2.0", "data": d2, **top}


# ---------- lorebook (SillyTavern native world format) ----------
def entry(uid, title, keys, content, opt):
    return {
        "uid": uid, "key": keys, "keysecondary": [], "comment": title, "content": content,
        "constant": opt.get("constant", False), "vectorized": False, "selective": True, "selectiveLogic": 0,
        "addMemo": True, "order": opt.get("order", 100), "position": 0, "disable": opt.get("disable", False),
        "ignoreBudget": False, "excludeRecursion": opt.get("disable", False), "preventRecursion": False,
        "matchPersonaDescription": False, "matchCharacterDescription": False, "matchCharacterPersonality": False,
        "matchCharacterDepthPrompt": False, "matchScenario": False, "matchCreatorNotes": False,
        "delayUntilRecursion": False, "probability": 100, "useProbability": True, "depth": 4, "outletName": "",
        "group": "", "groupOverride": False, "groupWeight": 100, "scanDepth": None, "caseSensitive": None,
        "matchWholeWords": None, "useGroupScoring": None, "automationId": "", "role": None, "sticky": 0,
        "cooldown": 0, "delay": 0, "triggers": [], "displayIndex": uid,
    }

def world_json():
    return {"name": WORLD_NAME, "entries": {str(i): entry(i, *e) for i, e in enumerate(L.E)}}


# ---------- checks ----------
SPOILER_TERMS = ["Ariane", "seeded", "permanent stalemate", "taking Vigie over", "Revenant is taking"]

def check():
    problems = []
    public = [(t, c) for t, k, c, o in L.E if not o.get("disable")]
    shown = {"description": C.DESCRIPTION, "scenario": C.SCENARIO, "first_mes": C.FIRST_MES,
             "persona": L.PERSONA, **{f"alt_{i+1}": g for i, g in enumerate(C.ALT_GREETINGS)}}
    for name, text in list(shown.items()) + public:
        for term in SPOILER_TERMS:
            if term.lower() in text.lower():
                problems.append(f"spoiler term {term!r} in {name}")
    if any("Revenant" in c for t, c in public if t == "Vigie"):
        problems.append("Vigie's public entry mentions the Revenant")
    # Every card and lorebook entry that names a character's age must give one.
    for t, k, c, o in L.E:
        if t in ("Kiriana", "Madelle", "Cassandra Vasseur", "Berta Holingsten", "Xenna", "Elen Valentine") \
                and not re.search(r"\b\d{2}\b", c):
            problems.append(f"{t} has no stated age")
    # Rough size: openers should leave room for a 640-token reply budget in play.
    for name, text in shown.items():
        if name.startswith(("first", "alt")) and len(text.split()) > 520:
            problems.append(f"{name} is long ({len(text.split())} words)")
    return problems


def main():
    OUT.mkdir(exist_ok=True)
    v2 = base64.b64encode(json.dumps(card_json("v2"), ensure_ascii=False).encode()).decode()
    v3 = base64.b64encode(json.dumps(card_json("v3"), ensure_ascii=False).encode()).decode()
    (OUT / CARD_FILE).write_bytes(png(400, 600, card_pixel, [("chara", v2), ("ccv3", v3)]))
    (OUT / "Le Moi.card.json").write_text(json.dumps(card_json("v3"), ensure_ascii=False, indent=2))
    (OUT / f"{WORLD_NAME}.json").write_text(json.dumps(world_json(), ensure_ascii=False, indent=2))
    (OUT / PERSONA_AVATAR).write_bytes(png(400, 400, persona_pixel))
    (OUT / "Damian persona.txt").write_text(L.PERSONA)

    problems = check()
    for p in problems:
        print("CHECK:", p)
    on = sum(1 for e in L.E if not e[3].get("disable"))
    print(f"built: card with {1 + len(C.ALT_GREETINGS)} openers; lorebook {on} entries on, {len(L.E) - on} spoilers off")
    if problems:
        sys.exit(1)

    if "--install" in sys.argv:
        targets = [(OUT / CARD_FILE, ST / "characters" / CARD_FILE),
                   (OUT / f"{WORLD_NAME}.json", ST / "worlds" / f"{WORLD_NAME}.json"),
                   (OUT / PERSONA_AVATAR, ST / "User Avatars" / PERSONA_AVATAR)]
        for src, dst in targets:
            # The persona avatar is Nathan's once installed (he may set a real picture): never replace it.
            # Card and lorebook are replaced only with --update, which discards edits made in SillyTavern.
            if dst.exists() and ("--update" not in sys.argv or dst.name == PERSONA_AVATAR):
                print("exists, kept:", dst)
                continue
            shutil.copyfile(src, dst)
            print("installed:", dst)


if __name__ == "__main__":
    main()
