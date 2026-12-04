@echo off
setlocal
chcp 65001 > nul
title Salt Sw ver.1 - Universal Testing Machine (UTM)

echo ======================================================================
echo    Salt Sw ver.1 — Universal Testing Machine (UTM) Software
echo ======================================================================
echo.

:: 1. 파이썬 실행 명령 찾기 (python → py -3 → py)
::    - python.org 설치본과 py 런처 설치본 어느 쪽이든 실행되도록 한다.
set "PY_CMD="
python -c "import sys" >nul 2>&1
if not errorlevel 1 (
    set "PY_CMD=python"
    goto :python_found
)

py -3 -c "import sys" >nul 2>&1
if not errorlevel 1 (
    set "PY_CMD=py -3"
    goto :python_found
)

py -c "import sys" >nul 2>&1
if not errorlevel 1 (
    set "PY_CMD=py"
    goto :python_found
)

echo [오류] Python을 찾지 못했습니다.
echo   - https://www.python.org 에서 Python 3.10 이상을 설치해 주세요.
echo   - 설치 화면에서 "Add python.exe to PATH" 를 체크하면 바로 실행됩니다.
echo.
pause
exit /b 1

:python_found
echo [확인] Python 실행 명령: %PY_CMD%
%PY_CMD% --version
echo.

:: 2. 필수 패키지 설치 확인
echo [1/2] 필수 라이브러리(PyQt6, pyqtgraph, reportlab 등) 확인 중...
%PY_CMD% -m pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo.
    echo [안내] 라이브러리 자동 설치에 실패했습니다.
    echo        이미 설치되어 있으면 그대로 실행되니, 아래 실행 결과를 확인해 주세요.
    pause
)

:: 3. 프로그램 실행
echo [2/2] Salt Sw ver.1 프로그램을 시작합니다...
echo.
%PY_CMD% main.py

if errorlevel 1 (
    echo.
    echo [안내] 프로그램이 오류로 종료되었습니다. 위 메시지를 확인해 주세요.
    pause
    exit /b 1
)

exit /b 0
