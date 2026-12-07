@echo off
rem Operation Phoenix 1.0 builder - double-click to run. Needs Python 3 (python.org) with numpy+pillow, Java 8+, and jpsxdec.jar.
cd /d "%~dp0"
where py >nul 2>nul && (py -3 phoenix_build.py) || (python phoenix_build.py)
echo.
pause
