@echo off
REM ? はやしんさまの記憶を復元するための起動スクリプト
setlocal

REM ? BASE = このバッチファイルのディレクトリ（AI-Companionルート）
set "BASE=%~dp0"
set "BASE=%BASE:~0,-1%"

REM ? PORTABLE_ROOT = 上位のPortableAppsディレクトリ（1つ上に上がる）
for %%I in ("%BASE%\..") do set "PORTABLE_ROOT=%%~fI"

REM ? Python実行ファイル
set "PYTHON=%PORTABLE_ROOT%\Python\python.exe"

REM ? スクリプトと出力
set "SCRIPT=%BASE%\scripts\nia\revive_her.py"
set "OUTFILE=%BASE%\revive_prompt.txt"

echo [INFO] BASE         = %BASE%
echo [INFO] PORTABLE_ROOT= %PORTABLE_ROOT%
echo [INFO] PYTHON       = %PYTHON%
echo [INFO] SCRIPT       = %SCRIPT%
echo [INFO] OUTFILE      = %OUTFILE%

REM ? UTF-8(BOM)で出力しつつPythonを呼び出す
"%PYTHON%" "%SCRIPT%" | powershell -Command "Set-Content -Path '%OUTFILE%' -Encoding UTF8"

if exist "%OUTFILE%" (
    echo (｀・ω・´) 出力成功しました！→ %OUTFILE%
    start notepad "%OUTFILE%"
) else (
    echo (；´Д｀) 出力に失敗しました…
)

pause
