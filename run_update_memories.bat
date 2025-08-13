@echo off
set PYTHON_PATH=D:\PortableApps\Python\python.exe
set SCRIPT_PATH=%~dp0scripts\nia\update_memories.py
echo memories 更新スクリプトを実行します…
"%PYTHON_PATH%" "%SCRIPT_PATH%"

pause
