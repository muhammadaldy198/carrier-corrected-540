# SPDX-License-Identifier: MIT
import ast, pathlib
src = pathlib.Path(__file__).parent / "main.py"
tree = ast.parse(src.read_text())
TEXT = next(n.value.value for n in ast.walk(tree) if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "TEXT")
print("LEN", len(TEXT))
assert 1 <= len(TEXT) <= 1000
assert TEXT.strip()
# dose vector closes: dosed oils 1.50ml into 8.50ml alcohol = 10.00ml dosed total
doses = [0.45, 0.15, 0.12, 0.08, 0.15, 0.30, 0.15, 0.03, 0.07]
assert round(sum(doses), 2) == 1.50, sum(doses)
assert round(1.50 + 8.50, 2) == 10.00
# carrier correction closes: 0.45ml at 10% = 0.05ml ambroxan + 0.40ml carrier
assert round(0.05 + 0.40, 2) == 0.45
aromatics = round(sum(doses) - 0.40, 2)
alcohol = round(8.50 + 0.40, 2)
assert aromatics == 1.10 and alcohol == 8.90, (aromatics, alcohol)
assert round(aromatics + alcohol, 2) == 10.00
assert round(aromatics / 10.00 * 100, 1) == 11.0
for tok in ["ambroxan 10% 0.45ml", "0.05ml ambroxan + 0.40ml carrier", "cedarwood 0.15ml", "fir balsam 0.12ml", "oakmoss 0.08ml", "cane 0.15ml", "amberwood 0.30ml", "ambergris 0.15ml", "jasmine 0.03ml", "saffron 0.07ml", "8.50ml alcohol", "aromatics 1.10ml", "alcohol 8.90ml", "total 10.00ml", "Seal dark 20C 4wk", "Chill 24h filter", "Patch-test forearm 24h", "2 sprays pulses", "store dark", "amberwood first = settled", "11%"]:
    assert tok in TEXT, tok
# banned axes absent as mechanisms
for bad in ["steep", "strain", "dissolve", "50%", "neckfill", "hazy", "warm-dose", "label-lock", "staged-join", "late-", "aerate", "tare"]:
    assert bad not in TEXT.lower(), bad
print("OK", len(TEXT), "chars; aromatics 1.10ml alcohol 8.90ml total 10.00ml 11%")
