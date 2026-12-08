#!/usr/bin/env python3
from pathlib import Path
p = Path("tools/style_lint.py")
s = p.read_text(encoding="utf-8")
old = '''NEG_PARALLEL = [
    re.compile(r"\\b(it|this|that|they|these|those)\\s+(is|are|was|were)n'?t\\b[^.!?]{0,90}[.;,]\\s*(it|they|this|that)\\s+(is|are|was|were)\\b", re.I),
    re.compile(r"\\bnot because\\b[^.!?]{0,90}\\bbut because\\b", re.I),
    re.compile(r"\\bnot\\b[^.!?]{0,60}\\s+[-\\u2013\\u2014]\\s+not\\b[^.!?]{0,60}", re.I),
    re.compile(r"\\b(is|are|was|were)n'?t\\b[^.!?]{0,70}\\.\\s*(it|they|this|that)\\s+(is|are|was|were)\\b", re.I),
]'''
new = '''NEG_PARALLEL = [
    re.compile(r"\\b(it|this|that|they|these|those)\\s+(is|are|was|were)n'?t\\b[^.!?]{0,90}[.;,]\\s*(it|they|this|that)\\s+(is|are|was|were)\\b", re.I),
    re.compile(r"\\bnot because\\b[^.!?]{0,90}\\bbut because\\b", re.I),
    re.compile(r"\\bnot\\b[^.!?]{0,60}\\s+[-\\u2013\\u2014]\\s+not\\b[^.!?]{0,60}", re.I),
    re.compile(r"\\b(is|are|was|were)n'?t\\b[^.!?]{0,70}\\.\\s*(it|they|this|that)\\s+(is|are|was|were)\\b", re.I),
    re.compile(r"\\b(it'?s|this is|that is|they'?re|these are|those are)\\s+not\\b[^.!?]{0,90}\\s+[-\\u2013\\u2014]\\s+(it'?s|they'?re|this is|that is)\\b", re.I),
    re.compile(r"\\bthis is not\\b[^.!?]{0,90};\\s*it'?s\\b", re.I),
]'''
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("negative parallelism patterns extended")
