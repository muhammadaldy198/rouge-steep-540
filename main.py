# SPDX-License-Identifier: MIT
"""Write the redo16 Baccarat Rouge 540 home recipe to /output/entry.txt."""

import os

TEXT = (
    "540, 10ml at 15%: supplier ambroxan 10% 0.45ml, cedarwood 0.15ml, "
    "fir balsam 0.12ml, oakmoss 0.08ml, cane 0.15ml, amberwood 0.30ml, "
    "ambergris 0.15ml, jasmine 0.03ml, saffron 0.07ml (oils 1.50ml, "
    "alcohol 8.50ml). Steep saffron in 1.00ml alcohol 48h/20C dark, strain; "
    "dissolve ambroxan in 7.50ml alcohol at 30C, add rest. Seal dark "
    "18-22C 4wk, turn weekly; chill 24h, filter. Patch-test 24h; "
    "2 sprays pulses, off eyes/flame; store dark; clear = settled."
    # ponytail: material-contact split below is the redo16 mechanism; numbers recomputed in test_main.py
)


def main() -> None:
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
