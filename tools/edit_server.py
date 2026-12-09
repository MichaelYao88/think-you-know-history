#!/usr/bin/env python3
"""Local browser editor for the factbook.

Run:
    python tools/edit_server.py
    edit.bat

Then open http://127.0.0.1:8765

Edits are written back to the manuscript blocks (not the generated facts/),
so rebuilding the site never overwrites them. Each save keeps a backup in
manuscript/.editor-backups/.
"""
from __future__ import annotations

import html
import re
import subprocess
import sys
import threading
import time
import urllib.parse
import webbrowser
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
BACKUPS = MS / ".editor-backups"
HOST = "127.0.0.1"
PORT = 8765

SOURCES = [
    ("01-ch1-2.md", "stocking"),
    ("01b-words.md", "stocking"),
    ("02-ch3-5.md", "stocking"),
    ("03-ch6-7.md", "stocking"),
    ("04-ch8-9.md", "stocking"),
    ("04b-filler.md", "stocking"),
    ("07-receipts.md", "receipts"),
    ("08-unplaced.md", "spare"),
    ("09-extras-quarantine.md", "extras"),
]

@dataclass
class Fact:
    id: str
    code: str
    title: str
    chapter: str
    book: str
    path: Path
    block: str
    hashes: str
    prefix: str
    body: str
    receipt: str

    @property
    def display_file(self) -> str:
        return self.path.name


def split_block(block: str) -> tuple[str, str, str, str, str]:
    lines = block.splitlines()
    heading = lines[0]
    m = re.match(r"^(#{2,3})\s+((?:[RSXD]\d+\.)\s+)?(.*)$", heading)
    if not m:
        raise ValueError(f"bad heading: {heading[:60]}")
    hashes, prefix, title = m.group(1), m.group(2) or "", m.group(3).strip()
    rest = "\n".join(lines[2:]).strip()
    receipt = ""
    rm = re.search(r"\*Receipt:(.*?)\*", rest, re.S)
    if rm:
        receipt = re.sub(r"\s+", " ", rm.group(1)).strip()
        rest = (rest[: rm.start()] + rest[rm.end():]).strip()
    body = re.sub(r"\n{3,}", "\n\n", rest).strip()
    return hashes, prefix, title, body, receipt


def scan_file(path: Path, book: str) -> list[Fact]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    has3 = any(l.startswith("### ") for l in lines)
    level = 3 if has3 else 2
    chapter = ""
    facts: list[Fact] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        hm = re.match(r"^(#{1,4})\s+(.*)$", line)
        if hm:
            hlevel = len(hm.group(1))
            if hlevel < level:
                chapter = hm.group(2).strip()
            if hlevel == level:
                code = ""
                for j in range(i + 1, min(i + 4, len(lines))):
                    cm = re.match(r"<!--\s*code:\s*(F\d+)\s*-->", lines[j].strip())
                    if cm:
                        code = cm.group(1)
                        break
                if code:
                    k = i + 1
                    while k < len(lines):
                        hm2 = re.match(r"^(#{1,4})\s+", lines[k])
                        if hm2 and len(hm2.group(1)) <= level:
                            break
                        k += 1
                    block = "\n".join(lines[i:k]).strip()
                    hashes, prefix, title, body, receipt = split_block(block)
                    facts.append(
                        Fact(
                            id=f"{path.name}|{code}",
                            code=code,
                            title=title,
                            chapter=chapter,
                            book=book,
                            path=path,
                            block=block,
                            hashes=hashes,
                            prefix=prefix,
                            body=body,
                            receipt=receipt,
                        )
                    )
                    i = k
                    continue
        i += 1
    return facts


def load_facts() -> list[Fact]:
    facts: list[Fact] = []
    for filename, book in SOURCES:
        path = MS / filename
        if path.exists():
            facts.extend(scan_file(path, book))
    return facts


def build_block(f: Fact, title: str, body: str, receipt: str) -> str:
    heading = f"{f.hashes} {f.prefix}{title.strip()}".rstrip()
    parts = [heading, f"<!-- code: {f.code} -->", "", body.strip()]
    if receipt.strip():
        parts += ["", f"*Receipt: {receipt.strip()}*"]
    return "\n".join(parts).strip() + "\n"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


LIST_PAGE = """<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Edit facts</title>
<style>
:root{{--bg:#f7f3ea;--ink:#1c1a17;--muted:#6f6a61;--line:#ddd5c7;--accent:#a33a31;--panel:#fffdf8}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--ink);font-family:Georgia,'Times New Roman',serif}}
.wrap{{max-width:900px;margin:0 auto;padding:32px 22px 80px}}
h1{{font-size:32px;margin:0 0 6px}} .sub{{color:var(--muted);margin:0 0 22px}}
input[type=search]{{width:100%;padding:12px 14px;border:1px solid var(--line);border-radius:8px;background:var(--panel);font:16px Georgia,serif;margin-bottom:18px}}
ul{{list-style:none;padding:0;margin:0}} li{{display:flex;gap:14px;align-items:baseline;padding:11px 0;border-bottom:1px solid var(--line)}}
.code{{font-family:ui-monospace,Consolas,monospace;font-size:11px;color:var(--muted);min-width:46px}}
a{{color:var(--accent);text-decoration:none}} a:hover{{text-decoration:underline}}
.meta{{color:var(--muted);font-size:12px;margin-left:auto;text-align:right}}
.warn{{color:#a33a31;font-size:12px}}
</style></head><body><div class="wrap">
<h1>Edit facts</h1>
<p class="sub">{count} facts in the manuscript. Click one to edit it.</p>
<input id="q" type="search" placeholder="Filter by code, title, chapter, or file">
<ul id="list">{items}</ul>
</div>
<script>
const q=document.getElementById('q'), list=document.getElementById('list');
q.addEventListener('input',()=>{{const v=q.value.toLowerCase(); for(const li of list.children){{li.style.display=li.dataset.search.includes(v)?'':'none';}}}});
</script></body></html>"""

EDIT_PAGE = """<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{code} — {title}</title>
<style>
:root{{--bg:#f7f3ea;--ink:#1c1a17;--muted:#6f6a61;--line:#ddd5c7;--accent:#a33a31;--panel:#fffdf8}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--ink);font-family:Georgia,'Times New Roman',serif}}
.wrap{{max-width:980px;margin:0 auto;padding:30px 22px 90px}}
a{{color:var(--accent);text-decoration:none}} a:hover{{text-decoration:underline}}
h1{{font-size:28px;margin:8px 0 4px}} .sub{{color:var(--muted);font-size:13px;margin:0 0 22px}}
label{{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:18px 0 6px}}
input[type=text],textarea{{width:100%;border:1px solid var(--line);border-radius:8px;background:var(--panel);color:var(--ink);padding:12px 14px;font:16px/1.6 Georgia,serif}}
textarea{{resize:vertical}}
.actions{{display:flex;gap:10px;align-items:center;margin-top:18px;flex-wrap:wrap}}
button{{border:0;border-radius:8px;padding:11px 18px;font:15px Georgia,serif;cursor:pointer}}
.save{{background:var(--accent);color:#fff}} .ghost{{background:var(--panel);border:1px solid var(--line);color:var(--ink)}}
.note{{color:var(--muted);font-size:12px}}
.flash{{background:#e8f0e4;border:1px solid #b9cbb1;padding:10px 14px;border-radius:8px;margin-bottom:16px;white-space:pre-wrap}}
.flash.err{{background:#f5e2df;border-color:#d9b3ac}}
.preview{{margin-top:24px;padding:18px 20px;background:var(--panel);border:1px solid var(--line);border-radius:8px;display:none}}
.preview h1,.preview h2,.preview h3{{margin-top:0}} .preview img{{max-width:100%;height:auto}}
</style></head><body><div class="wrap">
<a href="/">← All facts</a>
<h1>{code} — {title}</h1>
<p class="sub">{book} · {chapter} · {file}</p>
{flash}
<form method="post" action="/save/{id}">
<label for="title">Title</label>
<input id="title" type="text" name="title" value="{title_attr}">
<label for="body">Body (Markdown)</label>
<textarea id="body" name="body" rows="22">{body}</textarea>
<label for="receipt">Receipt / sources</label>
<textarea id="receipt" name="receipt" rows="3">{receipt}</textarea>
<div class="actions">
<button class="save" type="submit">Save &amp; rebuild</button>
<button class="ghost" type="button" id="previewBtn">Preview</button>
<span class="note">Ctrl+S saves. Edits go to {file}.</span>
</div>
</form>
<div class="preview" id="previewBox"></div>
</div>
<script>
const form=document.querySelector('form'), body=document.getElementById('body'), box=document.getElementById('previewBox');
document.getElementById('previewBtn').addEventListener('click', async()=>{{
  const r=await fetch('/preview',{{method:'POST',headers:{{'Content-Type':'application/x-www-form-urlencoded'}},body:'body='+encodeURIComponent(body.value)}});
  box.innerHTML=await r.text(); box.style.display='block'; box.scrollIntoView({{behavior:'smooth',block:'start'}});
}});
document.addEventListener('keydown',e=>{{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='s'){{e.preventDefault(); form.submit();}}}});
</script></body></html>"""


def page_list(facts: list[Fact]) -> str:
    items = []
    seen = {}
    for f in facts:
        seen[f.code] = seen.get(f.code, 0) + 1
    for f in facts:
        dup = seen[f.code] > 1
        search = f"{f.code} {f.title} {f.chapter} {f.file if hasattr(f,'file') else f.path.name} {f.book}".lower()
        warn = ' <span class="warn">duplicate code</span>' if dup else ''
        items.append(
            f'<li data-search="{esc(search)}"><span class="code">{esc(f.code)}</span>'
            f'<a href="/edit/{urllib.parse.quote(f.id)}">{esc(f.title)}</a>{warn}'
            f'<span class="meta">{esc(f.book)} · {esc(f.path.name)}</span></li>'
        )
    return LIST_PAGE.format(count=len(facts), items="\n".join(items))


def page_edit(facts: list[Fact], fid: str, flash: str = "") -> str:
    f = next((x for x in facts if x.id == fid), None)
    if not f:
        return "<h1>Not found</h1><p><a href='/'>Back</a></p>"
    return EDIT_PAGE.format(
        code=esc(f.code),
        title=esc(f.title),
        title_attr=esc(f.title),
        book=esc(f.book),
        chapter=esc(f.chapter),
        file=esc(f.path.name),
        id=urllib.parse.quote(f.id),
        body=esc(f.body),
        receipt=esc(f.receipt),
        flash=flash,
    )


FLASH: dict[str, str] = {}


class Handler(BaseHTTPRequestHandler):
    server_version = "FactEditor/1.0"

    def log_message(self, fmt, *args):
        print("%s - - %s" % (self.address_string(), fmt % args))

    def send_html(self, body: str, status: int = 200):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = urllib.parse.unquote(parsed.path)
        if path == "/":
            self.send_html(page_list(load_facts()))
            return
        if path.startswith("/edit/"):
            fid = path[len("/edit/"):]
            flash = FLASH.pop(fid, "")
            self.send_html(page_edit(load_facts(), fid, flash))
            return
        self.send_html("<h1>Not found</h1><p><a href='/'>Back</a></p>", 404)

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = urllib.parse.unquote(parsed.path)
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length).decode("utf-8")
        form = urllib.parse.parse_qs(raw, keep_blank_values=True)

        if path == "/preview":
            body = form.get("body", [""])[0]
            rendered = markdown.markdown(body, extensions=["extra", "sane_lists"])
            self.send_html(rendered)
            return

        if path.startswith("/save/"):
            fid = path[len("/save/"):]
            facts = load_facts()
            f = next((x for x in facts if x.id == fid), None)
            if not f:
                self.send_html("<h1>Fact not found</h1>", 404)
                return
            title = form.get("title", [f.title])[0]
            body = form.get("body", [f.body])[0]
            receipt = form.get("receipt", [f.receipt])[0]
            new_block = build_block(f, title, body, receipt)
            text = f.path.read_text(encoding="utf-8")
            if f.block not in text:
                FLASH[fid] = "Could not locate the original block. Nothing was saved."
                self.redirect(f"/edit/{urllib.parse.quote(fid)}")
                return
            BACKUPS.mkdir(parents=True, exist_ok=True)
            stamp = time.strftime("%Y%m%d-%H%M%S")
            (BACKUPS / f"{stamp}-{f.code}-{f.path.name}.md").write_text(f.block, encoding="utf-8")
            f.path.write_text(text.replace(f.block, new_block, 1), encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(ROOT / "tools" / "build_site.py")],
                cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8"
            )
            if proc.returncode == 0:
                FLASH[fid] = f"Saved. Site rebuilt ({proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else 'ok'})."
            else:
                FLASH[fid] = "Saved, but the site rebuild failed:\n" + (proc.stderr or proc.stdout)[-1500:]
            self.redirect(f"/edit/{urllib.parse.quote(fid)}")
            return

        self.send_html("<h1>Not found</h1>", 404)

    def redirect(self, location: str):
        self.send_response(303)
        self.send_header("Location", location)
        self.end_headers()


def main():
    port = PORT
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    server = ThreadingHTTPServer((HOST, port), Handler)
    url = f"http://{HOST}:{port}/"
    print(f"Fact editor running at {url}")
    print("Ctrl+C to stop.")
    threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
