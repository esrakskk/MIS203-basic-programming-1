from pathlib import Path
output = Path(__file__).resolve().parents[1] / "output" / "summary.txt"
output.parent.mkdir(exist_ok=True)
output.write_text("MIS203 report\nThree orders reviewed.\n", encoding="utf-8")
print(output)
