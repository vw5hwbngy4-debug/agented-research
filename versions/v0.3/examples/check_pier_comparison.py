"""Recalculate the structural and timing comparison from the sanitized native evidence."""
import argparse
import json
from pathlib import Path
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("receipt",type=Path,nargs="?",default=Path(__file__).resolve().parents[1]/"evidence/pier-pairs.json")
rows=json.loads(parser.parse_args().receipt.read_bytes())["records"]
rows={row["name"]:row for row in rows}
solid=rows["SolidFirstD3D9"]
repeat=rows["SolidLastD3D9"]
semi=rows["SemiD3D9"]
assert solid["nodes"]==repeat["nodes"]==2229 and semi["nodes"]==1465
assert solid["surfaces"]==repeat["surfaces"]==semi["surfaces"]==1457
m=lambda row:row["aggregate"]["median_ms"]
print(f"Saved BSP node reduction: {solid['nodes']-semi['nodes']} ({1-semi['nodes']/solid['nodes']:.1%})")
print(f"D3D9 p50: semisolid {m(semi):.3f} ms; solid repeats {m(solid):.3f} and {m(repeat):.3f} ms")
print(f"Solid repeated-baseline spread: {abs(m(repeat)-m(solid)):.3f} ms")
print("Interpretation: structural reduction demonstrated; exact performance effect remains uncertain.")
