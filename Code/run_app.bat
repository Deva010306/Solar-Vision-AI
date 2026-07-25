@echo off
echo.
echo  ===================================================
echo    Solar Vision AI — Starting Application
echo  ===================================================
echo.
cd /d "%~dp0"
py -3.13 -m streamlit run app.py
pause
