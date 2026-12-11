# PDF builder

Rebuild the typeset final-book PDF from the manuscript and the curated book order:

```text
python tools/make_pdf.py
```

Or use the Windows launcher:

```text
make-pdf.bat
```

Choose a different output path:

```text
python tools/make_pdf.py --out books/my-edition.pdf
```

The tool builds the print HTML, measures the articles at the print width, packs pages tightly, keeps titles with their opening paragraph, keeps table rows from splitting across pages, lets long facts split naturally, and prints the PDF with the local fonts.
