#!/usr/bin/env python3
"""Lock the Character, Lock the Look: one reusable AI-video formula.

Writes the formula (<=1000 characters) to /output/entry.txt.
Pure Python standard library only.
"""

import os

FORMULA = """LOCK THE LOOK:Pip,lantern-fox(original).1 SHEET front/side/back/3-4,6 expr,4 poses.
Paste verbatim always:'small rust-red fox,cream muzzle,black ear-tips,amber eyes,teal hooded coat,brass lantern,3-head,flat gouache,ink outline' hex B44A2B/F3E2C7/146B6B/D9A441;never paraphrase.
2 SHOT [anchors]+[1 verb]+[place,max3 props]+[35mm eye-level push-in]+[warm key/cool fill]+[style];neg:'extra limbs,face/outfit/color change,text,morph,flicker,new cast'.
3 LOCK seed4217+shot#;char-ref .8/style-ref .6 all shots;LoRA/adapter if any(20 crops,.7);still=frame1;reuse wardrobe/props/bg;cut on action/match,12f dissolve=time-skip.
4 VOICE 'warm young alto,slight rasp,calm,145wpm',same clone+seed;record first,max12 words/shot,animate to audio,lip-sync p/b/m;ambience -24dB,motif -18dB ducked,SFX=contact.
5 QC 4 takes,keep ears/coat/lantern/eyes exact;edit>2x upscale>24fps interpolate>deflicker>inpaint hands;H.264 1080p,-14LUFS. FIX drift:ref up/motion down;swap:freeze f1;lips:re-time;flicker:cfg down."""


def main() -> None:
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")
    # Read back and verify exactly what the gate will see.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    assert written == FORMULA + "\n"
    assert 1 <= len(written) <= 1000, f"entry.txt is {len(written)} characters"
    assert written.strip(), "entry.txt must not be only whitespace"


if __name__ == "__main__":
    main()
