# PowerShell용 프로젝트 설정 스크립트
Write-Host "FastAPI K8s 프로젝트 설정을 시작합니다..." -ForegroundColor Green

# Python 설치 확인
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python 버전: $pythonVersion" -ForegroundColor Blue
} catch {
    Write-Host "오류: Python이 설치되어 있지 않습니다." -ForegroundColor Red
    Write-Host "Python 3.8 이상을 설치하고 PATH에 추가하세요." -ForegroundColor Yellow
    exit 1
}

# Python 가상환경 생성
Write-Host "Python 가상환경을 생성합니다..." -ForegroundColor Blue
python -m venv venv
if ($LASTEXITCODE -ne 0) {
    Write-Host "오류: Python 가상환경 생성에 실패했습니다." -ForegroundColor Red
    exit 1
}

# 가상환경 활성화
Write-Host "가상환경을 활성화합니다..." -ForegroundColor Blue
& "venv\Scripts\Activate.ps1"

# 패키지 설치
Write-Host "Python 패키지를 설치합니다..." -ForegroundColor Blue
pip install --upgrade pip
pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "오류: 패키지 설치에 실패했습니다." -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "설정이 완료되었습니다!" -ForegroundColor Green
Write-Host ""
Write-Host "다음 명령어로 개발 서버를 시작할 수 있습니다:" -ForegroundColor Yellow
Write-Host "  .\scripts\run-dev.ps1" -ForegroundColor Cyan
Write-Host ""
Write-Host "또는 다음 명령어를 직접 실행하세요:" -ForegroundColor Yellow
Write-Host "  venv\Scripts\Activate.ps1" -ForegroundColor Cyan
Write-Host "  python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000" -ForegroundColor Cyan