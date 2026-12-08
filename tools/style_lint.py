#!/usr/bin/env python3
"""Scan fact pages for common AI prose tics.

Usage:
    python tools/style_lint.py            # readable report
    python tools/style_lint.py --json     # machine-readable
    python tools/style_lint.py F012 F034  # only these codes

This is a detector, not an automatic rewriter. The patterns are stylistic
signals; each hit needs a human/subagent judgement call.
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FACTS = ROOT / "facts"

KICKER = re.compile(
    r"\b(here'?s|here is)\s+(the kicker|the thing|where it gets interesting|"
    r"what most people miss|the deal|the starting point|the catch)\b",
    re.I,
)
THINK = re.compile(
    r"\b(think of it (as|like)|it'?s like a|imagine a world where|imagine if)\b",
    re.I,
)
VULN = re.compile(
    r"\b(and yes,|since we'?re being honest|if we'?re being honest|"
    r"i'?m openly|this is not a rant|let me be honest|to be honest|"
    r"i'?ll be honest)\b",
    re.I,
)
TRUTH = re.compile(
    r"\b(the truth is simple|the reality is simpler|history is unambiguous|"
    r"history is clear|the real story is|the question isn'?t|"
    r"what most people miss)\b",
    re.I,
)
GRAND = re.compile(
    r"\b(fundamentally reshape|define the next era|something entirely new|"
    r"world-historical|the fate of civilization|"
    r"reshape how we think about everything)\b",
    re.I,
)
LISTICLE = re.compile(
    r"\bthe (first|second|third|fourth|fifth|sixth)\s+"
    r"(takeaway|wall|problem|reason|thing|rule|step|part|lesson|point|issue|claim)\b",
    re.I,
)
NEG_PARALLEL = [
    re.compile(r"\b(it|this|that|they|these|those)\s+(is|are|was|were)n'?t\b[^.!?]{0,90}[.;,]\s*(it|they|this|that)\s+(is|are|was|were)\b", re.I),
    re.compile(r"\bnot because\b[^.!?]{0,90}\bbut because\b", re.I),
    re.compile(r"\bnot\b[^.!?]{0,60}\s+[-\u2013\u2014]\s+not\b[^.!?]{0,60}", re.I),
    re.compile(r"\b(is|are|was|were)n'?t\b[^.!?]{0,70}\.\s*(it|they|this|that)\s+(is|are|was|were)\b", re.I),
    re.compile(r"\b(it'?s|this is|that is|they'?re|these are|those are)\s+not\b[^.!?]{0,90}\s+[-\u2013\u2014]\s+(it'?s|they'?re|this is|that is)\b", re.I),
    re.compile(r"\bthis is not\b[^.!?]{0,90};\s*it'?s\b", re.I),
]
COUNTDOWN = re.compile(
    r"\bnot\s+[^.?!]{1,50}\.\s*not\s+[^.?!]{1,50}\.",
    re.I,
)
RHETORICAL = re.compile(
    r"\bthe\s+[a-z][a-z \-]{1,40}\?\s+[A-Z][^.!?]{0,50}\.",
)
FRAGMENT_SENT = re.compile(r"[^.!?]+[.!?]")

def body_of(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        return parts[2] if len(parts) == 3 else text
    return text

def paragraphs(body: str):
    return [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]

def sentence_lengths(par: str):
    sents = [s.strip() for s in FRAGMENT_SENT.findall(par) if s.strip()]
    return sents, [len(re.findall(r"[A-Za-z0-9'’-]+", s)) for s in sents]

def is_quoted(text: str, pos: int) -> bool:
    before = text[:pos]
    return before.count('"') % 2 == 1 or before.count('“') % 2 == 1

def scan(code: str, text: str):
    body = body_of(text)
    hits = []

    def add(kind, detail, context):
        hits.append({"code": code, "kind": kind, "detail": detail, "context": context})

    # short fragment clusters
    pars = paragraphs(body)
    for i, par in enumerate(pars):
        if par.startswith("![") or par.startswith("- ") or par.startswith("* ") or par.startswith("Video:") or par.startswith("Source:"):
            continue
        if '"' in par or "“" in par:
            continue
        sents, lens = sentence_lengths(par)
        if len(sents) >= 2 and all(n <= 5 for n in lens):
            add("short_fragments", "paragraph of short sentences", par[:240])
        if len(sents) == 1 and lens and lens[0] <= 3:
            add("short_fragments", "standalone very short paragraph", par[:240])

    for m in KICKER.finditer(body):
        add("kicker", m.group(0), body[max(0, m.start() - 80):m.end() + 80])
    for m in THINK.finditer(body):
        add("think_of_it", m.group(0), body[max(0, m.start() - 80):m.end() + 80])
    for m in VULN.finditer(body):
        add("false_vulnerability", m.group(0), body[max(0, m.start() - 80):m.end() + 80])
    for m in TRUTH.finditer(body):
        add("truth_is_simple", m.group(0), body[max(0, m.start() - 80):m.end() + 80])
    for m in GRAND.finditer(body):
        add("grandiose", m.group(0), body[max(0, m.start() - 80):m.end() + 80])

    listicle = list(LISTICLE.finditer(body))
    if len(listicle) >= 2:
        for m in listicle:
            add("listicle", m.group(0), body[max(0, m.start() - 80):m.end() + 80])

    for pat in NEG_PARALLEL:
        for m in pat.finditer(body):
            if is_quoted(body, m.start()):
                continue
            add("negative_parallelism", m.group(0), body[max(0, m.start() - 100):m.end() + 100])
    for m in COUNTDOWN.finditer(body):
        add("countdown", m.group(0), body[max(0, m.start() - 100):m.end() + 100])
    for m in RHETORICAL.finditer(body):
        add("rhetorical_question", m.group(0), body[max(0, m.start() - 80):m.end() + 80])

    # dedupe by kind + detail
    seen = set()
    out = []
    for h in hits:
        key = (h["kind"], h["detail"])
        if key in seen:
            continue
        seen.add(key)
        out.append(h)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("codes", nargs="*")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    files = sorted(FACTS.glob("F*.md"))
    if args.codes:
        wanted = {c.upper() for c in args.codes}
        files = [p for p in files if p.name.split("-")[0].upper() in wanted]

    all_hits = []
    for p in files:
        code = p.name.split("-")[0]
        all_hits.extend(scan(code, p.read_text(encoding="utf-8")))

    if args.json:
        print(json.dumps(all_hits, indent=2, ensure_ascii=False))
        return

    by_fact = {}
    for h in all_hits:
        by_fact.setdefault(h["code"], []).append(h)

    for code in sorted(by_fact):
        print(f"\n{code}")
        for h in by_fact[code]:
            print(f"  [{h['kind']}] {h['detail']}")
            print(f"    …{h['context']}…")

    print(f"\n{len(all_hits)} hits across {len(by_fact)} facts")

if __name__ == "__main__":
    main()
