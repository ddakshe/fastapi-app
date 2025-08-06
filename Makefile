# FastAPI K8s Sample 프로젝트 Makefile
.PHONY: help setup dev test docker-dev k8s-dev windows-help

help: ## 사용 가능한 명령어들을 보여줍니다
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

windows-help: ## Windows 사용자를 위한 도움말
	@echo "🪟 Windows 사용자용 가이드:"
	@echo ""
	@echo "Command Prompt 사용시:"
	@echo "  scripts\\setup.bat      - 프로젝트 설정"
	@echo "  scripts\\run-dev.bat    - 개발 서버 실행"
	@echo "  scripts\\run-docker.bat - Docker 실행"
	@echo ""
	@echo "PowerShell 사용시:"
	@echo "  .\\scripts\\setup.ps1     - 프로젝트 설정"
	@echo "  .\\scripts\\run-dev.ps1   - 개발 서버 실행"
	@echo ""
	@echo "PowerShell 실행 정책 오류시:"
	@echo "  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser"

setup: ## 프로젝트 초기 설정 (Linux/macOS)
	@echo "🔧 프로젝트 설정 시작..."
	python -m venv venv
	source venv/bin/activate && pip install --upgrade pip
	source venv/bin/activate && pip install -r requirements.txt
	@echo "✅ 설정 완료! 'make dev'로 서버를 시작하세요."

# 로컬 개발
dev: ## 로컬 개발 서버 실행 (가장 빠름)
	@echo "🚀 로컬 개발 서버 시작..."
	source venv/bin/activate && PYTHONPATH=. python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
	@echo "접속: http://localhost:8000"

# Docker 개발  
docker-dev: ## Docker로 개발 환경 실행
	@echo "🐳 Docker 개발 환경 시작..."
	docker build -t fastapi-app:latest .
	docker run -p 8000:8000 --name fastapi-dev fastapi-app:latest
	@echo "접속: http://localhost:8000"

# k8s 개발
k8s-dev: ## k8s 환경에서 개발 (포트 포워딩)
	@echo "☸️  k8s 개발 환경 시작..."
	@echo "1. Docker 이미지 빌드 중..."
	docker build -t fastapi-app:latest .
	@echo "2. k8s Pod 재시작 중..."
	kubectl delete pods -n fastapi-app -l app=fastapi-app --ignore-not-found=true
	@echo "3. Pod 시작 대기 중..."
	sleep 10
	@echo "4. 포트 포워딩 시작..."
	kubectl port-forward -n fastapi-app service/fastapi-service 8080:80 &
	@echo "접속: http://localhost:8080"
	@echo "종료: make k8s-stop"

k8s-stop: ## k8s 포트 포워딩 종료
	@echo "포트 포워딩 종료 중..."
	pkill -f "kubectl port-forward.*fastapi-service" || true

test: ## 테스트 실행
	@echo "🧪 테스트 실행 중..."
	source venv/bin/activate && python -m pytest app/tests/ -v

clean: ## 정리
	docker rm -f fastapi-dev || true
	make k8s-stop