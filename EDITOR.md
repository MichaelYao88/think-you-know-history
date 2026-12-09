# Fact editor

A local browser editor for the manuscript. It lists every fact, lets you edit
the title, body, and receipt, preview the Markdown, and saves directly back to
the manuscript source.

Run:

```text
edit.bat
```

or:

```text
python tools/edit_server.py
```

Then open <http://127.0.0.1:8765>. The browser should open automatically.

- Edits are written to the manuscript blocks in `manuscript/`, not to the
  generated `facts/` files.
- Saving rebuilds the site automatically.
- Each save keeps a copy of the previous block in `manuscript/.editor-backups/`.
- The server binds to `127.0.0.1` only.

To use a different port:

```text
python tools/edit_server.py 8770
```
