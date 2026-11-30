"""Analyze a local feedback file and write a compact report."""
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1]
SOURCE = BASE / "data" / "feedback.txt"
OUTPUT = BASE / "output" / "feedback_report.txt"
KEYWORDS = ("queue", "staff", "payment", "product")

def clean_line(line):
    return " ".join(line.strip().split())

def words(line):
    return re.findall(r"[a-z]+", line.lower())

def analyze(lines):
    counts = {keyword: 0 for keyword in KEYWORDS}
    cleaned = []
    for line in lines:
        line = clean_line(line)
        if not line:
            continue
        cleaned.append(line)
        tokens = words(line)
        for keyword in KEYWORDS:
            counts[keyword] += tokens.count(keyword)
    return cleaned, counts

def build_report(lines, counts):
    report = ["CUSTOMER FEEDBACK REPORT", "=" * 32]
    report.append(f"Comments reviewed: {len(lines)}")
    report.append("Keyword mentions:")
    for keyword, count in counts.items():
        report.append(f"  {keyword}: {count}")
    report.append("Comments:")
    report.extend(f"  {number}. {line}" for number, line in enumerate(lines, 1))
    return "\n".join(report) + "\n"

def main():
    try:
        raw = SOURCE.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"Missing file: {SOURCE}")
        return
    lines, counts = analyze(raw.splitlines())
    report = build_report(lines, counts)
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(report, encoding="utf-8")
    print(report)
    print(f"Saved to {OUTPUT}")

if __name__ == "__main__":
    assert clean_line("  long   queue ") == "long queue"
    main()
