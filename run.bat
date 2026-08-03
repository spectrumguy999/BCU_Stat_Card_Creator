@echo off
title BCU Stat Card

:menu
cls
echo ============================
echo      BCU Stat Card
echo ============================
echo.
echo [1] Enemy Card Generator
echo [2] Stage Card Generator
echo [3] Exit
echo.

choice /c 123 /n /m "Select: "

if errorlevel 3 exit
if errorlevel 2 goto stage
if errorlevel 1 goto enemy

:enemy
python main.py
pause
goto menu

:stage
python stage_main.py
pause
goto menu