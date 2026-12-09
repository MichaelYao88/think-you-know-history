# Fact editor

There are two ways to edit.

## Browser editor on GitHub Pages

Open:

<https://michaelyao88.github.io/think-you-know-history/editor.html>

Create a **fine-grained GitHub token** limited to this repository with
**Contents: Read and write**, paste it into the editor, and save. The token is
kept in that browser tab only.

Saving commits the manuscript change to GitHub. A GitHub Action
(`.github/workflows/rebuild.yml`) then runs `tools/build_site.py` and commits
the regenerated `docs/` and `facts/`, so GitHub Pages updates automatically.

The editor can change the title, body, and receipt. It does not rebuild the
PDF; use the local PDF builder for that.

## Local editor

A local server is still available:

```text
edit.bat
```

or:

```text
python tools/edit_server.py
```

Then open <http://127.0.0.1:8765>. It edits the manuscript in place, rebuilds
the site immediately, and keeps backups in `manuscript/.editor-backups/`.

To use a different port:

```text
python tools/edit_server.py 8770
```
