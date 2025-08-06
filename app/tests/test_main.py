"""
메인 애플리케이션 테스트
FastAPI 애플리케이션의 주요 엔드포인트들을 테스트합니다.
"""

import pytest
from fastapi.testclient import TestClient
from typing import Dict, Any

from app.main import app

client = TestClient(app)


class TestHealthEndpoints:
    """헬스 체크 엔드포인트 테스트 클래스"""
    
    def test_health_check(self) -> None:
        """헬스 체크 엔드포인트 테스트"""
        response = client.get("/api/v1/health")
        assert response.status_code == 200
        
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "fastapi-k8s-sample"
        assert "version" in data
    
    def test_readiness_check(self) -> None:
        """준비 상태 체크 엔드포인트 테스트"""
        response = client.get("/api/v1/ready")
        assert response.status_code == 200
        
        data = response.json()
        assert data["status"] == "ready"
        assert "checks" in data
        assert data["checks"]["database"] == "ok"
        assert data["checks"]["cache"] == "ok"


class TestRootEndpoint:
    """루트 엔드포인트 테스트 클래스"""
    
    def test_root_endpoint(self) -> None:
        """루트 엔드포인트 테스트"""
        response = client.get("/")
        assert response.status_code == 200
        
        data = response.json()
        assert "message" in data
        assert "version" in data


class TestUserEndpoints:
    """사용자 엔드포인트 테스트 클래스"""
    
    def test_create_user(self) -> None:
        """사용자 생성 테스트"""
        user_data = {
            "email": "test@example.com",
            "full_name": "테스트 사용자",
            "password": "testpassword123"
        }
        
        response = client.post("/api/v1/users", json=user_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["email"] == user_data["email"]
        assert data["full_name"] == user_data["full_name"]
        assert data["is_active"] is True
        assert "id" in data
    
    def test_create_duplicate_user(self) -> None:
        """중복 사용자 생성 테스트"""
        user_data = {
            "email": "duplicate@example.com",
            "full_name": "중복 사용자",
            "password": "testpassword123"
        }
        
        # 첫 번째 사용자 생성
        response1 = client.post("/api/v1/users", json=user_data)
        assert response1.status_code == 200
        
        # 두 번째 동일한 이메일로 사용자 생성 시도
        response2 = client.post("/api/v1/users", json=user_data)
        assert response2.status_code == 400
        assert "이미 등록된 이메일입니다" in response2.json()["detail"]
    
    def test_login_user(self) -> None:
        """사용자 로그인 테스트"""
        # 먼저 사용자 생성
        user_data = {
            "email": "login@example.com",
            "full_name": "로그인 테스트",
            "password": "loginpassword123"
        }
        
        create_response = client.post("/api/v1/users", json=user_data)
        assert create_response.status_code == 200
        
        # 로그인 시도
        login_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        
        login_response = client.post("/api/v1/login", json=login_data)
        assert login_response.status_code == 200
        
        token_data = login_response.json()
        assert "access_token" in token_data
        assert token_data["token_type"] == "bearer"
    
    def test_login_invalid_credentials(self) -> None:
        """잘못된 로그인 정보 테스트"""
        login_data = {
            "email": "nonexistent@example.com",
            "password": "wrongpassword"
        }
        
        response = client.post("/api/v1/login", json=login_data)
        assert response.status_code == 401
        assert "이메일 또는 패스워드가 올바르지 않습니다" in response.json()["detail"]