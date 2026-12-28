"""Check published catalog headline totals and unique names."""
import re
from pathlib import Path
text = (Path(__file__).resolve().parents[1] / "CATALOG.md").read_text(encoding="utf-8")
rows = [line.split("|")[1:5] for line in text.splitlines()
        if re.search(r"\| (Released|In Use) \|", line)]
names = [re.sub(r"^\[([^]]+)\].*", r"\1", row[0].strip()) for row in rows]
counts = [len(rows), len(re.findall(r"^## .+", text, re.M))-1,
          sum(row[2].strip()=="Released" for row in rows),
          sum(row[2].strip()=="In Use" for row in rows)]
m = re.search(r"(\d+) skills .*? (\d+) families .*? (\d+) released .*? (\d+) in use", text)
if not m or counts != list(map(int,m.groups())) or len(names) != len(set(names)):
    raise SystemExit(f"Catalog mismatch: {counts}")
print("Catalog verified:", counts)
