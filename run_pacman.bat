@echo off
title Pacman Game
cd /d "%~dp0"
echo Starting Pac-Man Game...
python run.py
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Game ended with error code %ERRORLEVEL%.
    pause
)
