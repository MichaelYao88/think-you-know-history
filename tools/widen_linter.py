#!/usr/bin/env python3
from pathlib import Path
p = Path("tools/style_lint.py")
s = p.read_text(encoding="utf-8")
old = '''        if len(sents) == 1 and lens and lens[0] <= 3:
            # flag only if adjacent to another very short paragraph
            prev_short = i > 0 and sentence_lengths(pars[i - 1])[1] and max(sentence_lengths(pars[i - 1])[1]) <= 3
            next_short = i + 1 < len(pars) and sentence_lengths(pars[i + 1])[1] and max(sentence_lengths(pars[i + 1])[1]) <= 3
            if prev_short or next_short:
                add("short_fragments", "run of very short paragraphs", par[:240])'''
new = '''        if len(sents) == 1 and lens and lens[0] <= 3:
            add("short_fragments", "standalone very short paragraph", par[:240])'''
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("short fragment detection widened")
