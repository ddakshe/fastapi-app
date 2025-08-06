@echo off
REM Windows용 개발 서버 실행 스크립트
echo FastAPI 개발 서버를 시작합니다...

REM 가상환경 존재 확인
if not exist "venv\Scripts\activate.bat" (
    echo 오류: 가상환경이 존재하지 않습니다.
    echo 먼저 scripts\setup.bat을 실행하세요.
    pause
    exit /b 1
)

REM 가상환경 활성화
call venv\Scripts\activate.bat

REM 환경변수 설정
set PYTHONPATH=%cd%

REM 개발 서버 실행
echo 서버가 http://localhost:8000 에서 실행됩니다.
echo 종료하려면 Ctrl+C를 누르세요.
echo.
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000