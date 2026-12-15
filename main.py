#!/usr/bin/env python3
"""Write one reusable AI image formula locking face, style and light."""
import os

FACE = (
    "FACE Mara Voss,38:oval,jaw=.72xcheeks,square chin;almond eyes,1-eye "
    "gap,6mm left-brow scar;thin upper,full lower lip,2mm "
    "tooth gap;porous tan skin,4mm mole,mouth-right;"
    "widow's-peak,2cm silver left-temple streak.Never mirror."
)
STYLE = (
    "STYLE matte gouache,dry-brush grain;ONLY #1E2A32 #14666B #C45A2D "
    "#EFE3CC;3200K hard key 45deg cam-left,2 stops>fill,6500K cyan rim "
    "cam-right;deep contrast,lifted blacks."
)
TEMPLATE = (
    "TEMPLATE FACE+STYLE verbatim+POSE={3/4 stance}+WARDROBE={rust jacket}"
    "+CAMERA={85mm eye-level waist-up}+SCENE={bone wall};LOCK same seed+"
    "ref face @0.85;NEG age drift,smoothing.New face:swap FACE only."
)
SCENES = (
    "SCENES 1 striding,oilskin+lantern,35mm full-body,rainy ferry;"
    "2 laughing back,apron,50mm,market stall;"
    "3 arms crossed,turtleneck,85mm close-up,studio."
    "All:scar+mole+streak,key left,rim right."
)
CHECKLIST = (
    "CHECK PASS/FAIL:scar/mole/streak right sides;almond eyes,1-eye gap,"
    "tooth gap;shadows+cyan rim right;>=90% 4 hex hues,no new hue>5%;"
    "pores/grain,unsmoothed;5-finger hands."
    "Fail:rerender same seed,FACE/STYLE fixed."
)

PARTS = [FACE, STYLE, TEMPLATE, SCENES, CHECKLIST]
ENTRY = "\n".join(PARTS) + "\n"

REQUIRED = (
    "Mara Voss", "scar", "mole", "silver", "#14666B", "3200K",
    "POSE={", "WARDROBE={", "CAMERA={", "SCENE={", "seed",
    "ref face", "0.85", "PASS/FAIL", "almond",
)


def validate(entry: str) -> str:
    assert 900 <= len(entry) <= 1000, len(entry)
    assert entry.endswith("\n") and entry.count("\n") == len(PARTS)
    missing = [marker for marker in REQUIRED if marker not in entry]
    assert not missing, missing
    return entry


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(validate(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
