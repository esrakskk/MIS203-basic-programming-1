from pathlib import Path
source = Path(__file__).resolve().parents[1] / "data" / "missing.txt"
try:
    print(source.read_text(encoding="utf-8"))
except FileNotFoundError:
    print("The file is missing. Check its path.")
