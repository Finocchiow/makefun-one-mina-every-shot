#!/usr/bin/env python3
"""Lock the Character, Lock the Look: one character, consistent every shot.

The formula locks identity before motion: a verbatim LOCK line plus a
reference sheet anchor every shot, the seed only supports the reference,
and a state line pins wardrobe, props, and set. Sound is one synthetic
voice with lines recorded first so lip-sync follows the waveform, and the
finish step rejects any first, contact, or last frame whose face, hair,
or outfit drifts from the sheet. Swap the LOCK line and the same workflow
carries a different character.
"""
import os
from pathlib import Path

LINES = [
    '1 LOCK: "Mina, 9, round face, gap-tooth grin, black bob, red clip, '
    'screen-left, mustard hoodie, teal shorts, head:body 1:4, '
    '#F2B705/#0E7C7B." Sheet front/side/3-4, 6 faces, 4 poses=MINA_ref. '
    'Swap LOCK line, same workflow; hues stay, lighting changes only.',
    '2 SHOT: "[ref+lock], [action], [default 35mm eye-level; vary scale], '
    '[place/light], 2D outline --seed 4217 --ref MINA_ref --neg extra '
    'fingers/characters, outfit/hair change, background drift, text."',
    '3 CONTINUITY: ref anchors all shots, seed supports; LoRA optional '
    'for series; state line ("hoodie dry, kitchen dawn") locks props/set; '
    'match-cut; inpaint drift only.',
    '4 SOUND: one young cheerful synthetic voice, no real-child clone; '
    'same TTS, -14 LUFS. Lines first, lip-sync to waveform; music -18dB '
    'under speech.',
    '5 FINISH: edit>upscale 2x>24fps>deflicker; QC first/contact/last vs '
    'sheet: reject if face/hair/outfit differs; regen max 3, then '
    'inpaint/cut. 1080x1920.',
    '6 FIX: drift=ref up/denoise down; swap=lock+neg; flicker=shorten shot.',
]
TEXT = "\n".join(LINES)
GATE = 1000


def validate(text: str) -> None:
    """Hold the formula to the bounty gate: 1 to 1000 characters."""
    if not 1 <= len(text) <= GATE:
        raise ValueError(f"text is {len(text)} characters, gate is {GATE}")
    for step in ("1 LOCK", "2 SHOT", "3 CONTINUITY", "4 SOUND",
                 "5 FINISH", "6 FIX"):
        if step not in text:
            raise ValueError(f"formula is missing the {step} step")
    # Identity anchors must survive verbatim: clip side and palette hexes.
    for anchor in ("red clip, screen-left", "#F2B705/#0E7C7B", "MINA_ref"):
        if anchor not in text:
            raise ValueError(f"formula lost the {anchor!r} anchor")


def output_dir() -> Path:
    """The harness names the output directory; locally it is ./out."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))


def main() -> None:
    validate(TEXT)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(f"{len(TEXT)}/{GATE} characters")


if __name__ == "__main__":
    main()
