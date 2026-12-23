#!/usr/bin/env python3
"""Classify People-team requests. Usage: classify.py requests.csv output.csv
Reads the input only; writes output.csv with columns request_id, category, urgent."""
import csv, re, sys

import difflib

KEYWORDS = {
    "Leave": ["leave"],
    "Payroll": ["payslip", "payroll", "payment", "bank details"],
    "Equipment": ["keyboard", "laptop", "headset", "mouse", "monitor"],
    "Policy question": ["policy", "training budget"],
}

def classify(text):
    """Find every category keyword in the text (typos allowed, cutoff 0.8).
    One category -> that one. Several -> the one named first (the main request).
    None -> unsure."""
    t = text.lower()
    first = {}  # category -> earliest position
    for cat, words in KEYWORDS.items():
        for w in words:
            m = re.search(r"\b" + re.escape(w) + r"\b", t)
            if m:
                first[cat] = min(first.get(cat, 10**9), m.start())
    for m in re.finditer(r"[a-z]{5,}", t):  # typo tolerance on single words
        for cat, words in KEYWORDS.items():
            for w in words:
                if " " not in w and difflib.SequenceMatcher(None, m.group(), w).ratio() >= 0.8:
                    first[cat] = min(first.get(cat, 10**9), m.start())
    return min(first, key=first.get) if first else "unsure"

def urgent(text):
    return "yes" if re.search(r"\b(urgent|today)\b", text, re.I) else "no"

def main(src, dst):
    with open(src, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["request_id", "category", "urgent"])
        for r in rows:
            w.writerow([r["request_id"], classify(r["text"]), urgent(r["text"])])
    print(f"{len(rows)} requests written to {dst}")

def notes(folder):
    """Connected source, READ-ONLY: classify each *.txt note (not README) and print."""
    import glob, os
    for p in sorted(glob.glob(os.path.join(folder, "*.txt"))):
        if os.path.basename(p).lower() == "readme.txt":
            continue
        txt = open(p, encoding="utf-8").read().strip()
        print(f"{os.path.basename(p)}: {classify(txt)}, urgent={urgent(txt)} | {txt}")

if __name__ == "__main__":
    if sys.argv[1] == "--notes":
        notes(sys.argv[2])
    else:
        main(sys.argv[1], sys.argv[2])
