@echo off
REM Windows용 프로젝트 설정 스크립트
echo FastAPI K8s 프로젝트 설정을 시작합니다...

REM Python 가상환경 생성
echo Python 가상환경을 생성합니다...
python -m venv venv
if %errorlevel% neq 0 (
    echo 오류: Python 가상환경 생성에 실패했습니다.
    echo Python 3.8 이상이 설치되어 있는지 확인하세요.
    pause
    exit /b 1
)

REM 가상환경 활성화
echo 가상환경을 활성화합니다...
call venv\Scripts\activate.bat

REM 패키지 설치
echo Python 패키지를 설치합니다...
pip install --upgrade pip
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo 오류: 패키지 설치에 실패했습니다.
    pause
    exit /b 1
)

echo.
echo 설정이 완료되었습니다!
echo.
echo 다음 명령어로 개발 서버를 시작할 수 있습니다:
echo   scripts\run-dev.bat
echo.
echo 또는 다음 명령어를 직접 실행하세요:
echo   venv\Scripts\activate.bat
echo   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
echo.
pause