@echo off
REM Windows용 Docker 실행 스크립트
echo Docker를 사용하여 FastAPI 앱을 실행합니다...

REM Docker 설치 확인
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 오류: Docker가 설치되어 있지 않거나 실행 중이지 않습니다.
    echo Docker Desktop을 설치하고 실행하세요.
    pause
    exit /b 1
)

REM Docker 이미지 빌드
echo Docker 이미지를 빌드합니다...
docker build -t fastapi-app:latest .
if %errorlevel% neq 0 (
    echo 오류: Docker 이미지 빌드에 실패했습니다.
    pause
    exit /b 1
)

REM Docker 컨테이너 실행
echo Docker 컨테이너를 실행합니다...
echo 서버가 http://localhost:8000 에서 실행됩니다.
echo 종료하려면 Ctrl+C를 누르세요.
echo.
docker run --rm -p 8000:8000 --name fastapi-container fastapi-app:latest