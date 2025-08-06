# PowerShell용 개발 서버 실행 스크립트
Write-Host "FastAPI 개발 서버를 시작합니다..." -ForegroundColor Green

# 가상환경 존재 확인
if (-not (Test-Path "venv\Scripts\Activate.ps1")) {
    Write-Host "오류: 가상환경이 존재하지 않습니다." -ForegroundColor Red
    Write-Host "먼저 .\scripts\setup.ps1을 실행하세요." -ForegroundColor Yellow
    exit 1
}

# 가상환경 활성화
& "venv\Scripts\Activate.ps1"

# 환경변수 설정
$env:PYTHONPATH = Get-Location

# 개발 서버 실행
Write-Host "서버가 http://localhost:8000 에서 실행됩니다." -ForegroundColor Blue
Write-Host "종료하려면 Ctrl+C를 누르세요." -ForegroundColor Yellow
Write-Host ""
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000