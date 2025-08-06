# FastAPI Kubernetes Sample

Kubernetes에서 실행되는 FastAPI 샘플 프로젝트입니다.

## 🚀 빠른 시작

### **요구사항**
- Python 3.8+
- Docker (선택사항)
- Kubernetes/minikube (배포용)

### **로컬 개발 환경 설정**

#### **Linux/macOS:**
```bash
# 프로젝트 설정
make setup

# 개발 서버 실행
make dev

# 또는 수동으로:
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### **Windows (Command Prompt):**
```cmd
# 프로젝트 설정
scripts\setup.bat

# 개발 서버 실행
scripts\run-dev.bat

# 또는 수동으로:
python -m venv venv
venv\Scripts\activate.bat
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### **Windows (PowerShell):**
```powershell
# 실행 정책 설정 (최초 1회)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 프로젝트 설정
.\scripts\setup.ps1

# 개발 서버 실행
.\scripts\run-dev.ps1
```

## 🐳 Docker 실행

### **Linux/macOS:**
```bash
# Docker 빌드 및 실행
make docker-dev

# 또는:
docker build -t fastapi-app:latest .
docker run --rm -p 8000:8000 fastapi-app:latest
```

### **Windows:**
```cmd
# Command Prompt
scripts\run-docker.bat

# 또는 PowerShell에서:
docker build -t fastapi-app:latest .
docker run --rm -p 8000:8000 fastapi-app:latest
```

## ☸️ Kubernetes 배포

### **minikube 설정**
```bash
# minikube 시작
minikube start

# 네임스페이스 및 리소스 배포
kubectl apply -f k8s/

# Pod 상태 확인
kubectl get pods -n fastapi-app

# 로컬 접근 (port-forward)
kubectl port-forward -n fastapi-app service/fastapi-service 8080:80
```

### **서비스 접근 방법**

#### **1. Port Forward (권장)**
```bash
kubectl port-forward -n fastapi-app service/fastapi-service 8080:80
# http://localhost:8080/api/v1/docs
```

#### **2. NodePort (minikube)**
```bash
minikube ip  # IP 확인
# http://<minikube-ip>:30080/api/v1/docs
```

#### **3. LoadBalancer (minikube tunnel)**
```bash
# 별도 터미널에서 실행
minikube tunnel

# External IP 확인
kubectl get svc -n fastapi-app
```

## 📁 프로젝트 구조

```
test-fastapi/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── api.py
│   │       └── endpoints/
│   │           ├── auth.py
│   │           ├── health.py
│   │           └── users.py
│   ├── core/
│   │   └── config.py
│   ├── models/        # SQLAlchemy 모델 (데이터베이스)
│   ├── schemas/       # Pydantic 스키마 (API 검증)
│   └── main.py
├── k8s/
│   ├── namespace.yaml
│   ├── configmap.yaml
│   ├── secret.yaml
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── scripts/           # Windows 스크립트
│   ├── setup.bat
│   ├── setup.ps1
│   ├── run-dev.bat
│   └── run-dev.ps1
├── Dockerfile
├── Makefile          # Linux/macOS용
├── requirements.txt
└── README.md
```

## 🔧 주요 엔드포인트

- **API 문서**: http://localhost:8000/api/v1/docs
- **ReDoc**: http://localhost:8000/api/v1/redoc
- **Health Check**: http://localhost:8000/api/v1/health
- **Readiness**: http://localhost:8000/api/v1/ready

## 🛠️ 개발 도구

### **코드 품질**
```bash
# 린팅
flake8 app/

# 포맷팅
black app/
isort app/

# 타입 체크
mypy app/
```

### **테스트**
```bash
# 테스트 실행
pytest

# 커버리지
pytest --cov=app
```

## 🌍 환경 변수

주요 환경 변수들은 `k8s/configmap.yaml`과 `k8s/secret.yaml`에서 관리됩니다:

| 변수명 | 설명 | 기본값 |
|--------|------|--------|
| `DEBUG` | 디버그 모드 | `true` |
| `ENABLE_DOCS` | API 문서 활성화 | `true` |
| `PROJECT_NAME` | 프로젝트 이름 | `FastAPI K8s Sample` |
| `API_V1_STR` | API v1 prefix | `/api/v1` |
| `BACKEND_CORS_ORIGINS_STR` | CORS 허용 도메인 | `http://localhost:3000,...` |

## 🚨 문제 해결

### **Windows에서 PowerShell 실행 정책 오류**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### **Python 가상환경 활성화 실패**
```bash
# Linux/macOS
source venv/bin/activate

# Windows CMD
venv\Scripts\activate.bat

# Windows PowerShell
venv\Scripts\Activate.ps1
```

### **Port 충돌**
```bash
# 다른 포트 사용
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

## 📝 라이센스

MIT License