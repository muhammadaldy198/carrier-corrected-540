# SPDX-License-Identifier: MIT
"""Write the paidgate2 Baccarat Rouge 540 home recipe to /output/entry.txt."""

import os

TEXT = "540 honest 11%: ambroxan 10% 0.45ml (0.05ml ambroxan + 0.40ml carrier), cedarwood 0.15ml, fir balsam 0.12ml, oakmoss 0.08ml, cane 0.15ml, amberwood 0.30ml, ambergris 0.15ml, jasmine 0.03ml, saffron 0.07ml into 8.50ml alcohol: aromatics 1.10ml, alcohol 8.90ml, total 10.00ml. Seal dark 20C 4wk turn weekly. Chill 24h filter. Patch-test forearm 24h; 2 sprays pulses off eyes/flame; store dark; amberwood first = settled."
# ponytail: carrier-corrected strength (10% dose = 0.05ml ambroxan + 0.40ml carrier; aromatics 1.10ml in 10.00ml = 11%) is the paidgate2 mechanism; closure recomputed in test_main.py


def main() -> None:
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
