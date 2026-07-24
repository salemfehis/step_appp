@echo off
REM ============================================================
REM  Construction du .exe pour STEP - Dimensionnement (Windows)
REM  A executer sur une machine Windows, dans le dossier du projet.
REM ============================================================

echo [1/3] Installation des dependances...
pip install -r requirements.txt

echo [2/3] Nettoyage des anciens builds...
rmdir /s /q build 2>nul
rmdir /s /q dist 2>nul
del /q STEP-Dimensionnement.spec 2>nul

echo [3/3] Compilation avec PyInstaller...
pyinstaller --onefile --windowed --name "STEP-Dimensionnement" ^
  --add-data "app.py;." ^
  --add-data "static;static" ^
  --add-data ".streamlit;.streamlit" ^
  --collect-all streamlit ^
  --collect-all pandas ^
  --collect-all webview ^
  --hidden-import streamlit.web.cli ^
  --hidden-import streamlit.runtime.scriptrunner.magic_funcs ^
  launcher.py

echo.
echo ============================================================
echo Termine. Le fichier .exe se trouve dans le dossier dist\
echo ============================================================
pause
