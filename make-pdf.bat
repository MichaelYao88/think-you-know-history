@echo off
setlocal
python "%~dp0tools\make_pdf.py" %*
endlocal
