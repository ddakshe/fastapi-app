"""
API v1 라우터 통합 모듈
모든 v1 엔드포인트를 하나의 라우터로 통합합니다.
"""

from fastapi import APIRouter

from app.api.v1.endpoints import health, users

api_router = APIRouter()

# 각 엔드포인트 라우터 포함
api_router.include_router(health.router, prefix="", tags=["health"])
api_router.include_router(users.router, prefix="", tags=["users"])