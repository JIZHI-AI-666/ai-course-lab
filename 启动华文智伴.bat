@echo off
chcp 65001 >nul
cd /d "%~dp0"
py -3.12 "启动华文智伴.py"
if errorlevel 1 pause
