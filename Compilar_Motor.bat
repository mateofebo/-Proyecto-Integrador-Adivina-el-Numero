@echo off
cd /d "%~dp0"
g++ -std=c++17 -O2 cpp_datos/main.cpp -o cpp_datos/motor.exe
pause
