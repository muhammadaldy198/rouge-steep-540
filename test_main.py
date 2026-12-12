# SPDX-License-Identifier: MIT
"""Independent recompute of the graded recipe text in main.py."""

import ast
import pathlib
import re

src = pathlib.Path(__file__).with_name("main.py").read_text(encoding="utf-8")
tree = ast.parse(src)
text = None
for node in tree.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "TEXT":
        text = ast.literal_eval(node.value)
assert text is not None
print("OK", len(text), "chars", len(text.encode()), text)

# Independent parse: every ingredient dose must carry ml
doses = re.findall(r"(ambroxan 10%|cedarwood|fir balsam|oakmoss|cane|amberwood|ambergris|jasmine|saffron) (\d+\.\d+)ml", text)
vals = {k: float(v) for k, v in doses}
print(doses)
assert len(doses) == 9, doses
total = sum(vals.values())
print("oils", total)
assert abs(total - 1.50) < 1e-9
assert abs(total / 10.0 - 0.15) < 1e-9
assert "1.50ml" in text and "8.50ml" in text
assert "Steep saffron in 1.00ml" in text and "48h/20C" in text
assert "dissolve ambroxan in 7.50ml alcohol at 30C" in text
assert "1.00" in text and "7.50" in text
assert 1 <= len(text) <= 1000
assert len(text) <= 452, len(text)
print("PASS oils=1.50ml 15% of 10ml; len<=", len(text))
