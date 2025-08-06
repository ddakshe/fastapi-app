"""
헬스 체크 엔드포인트
k8s의 liveness/readiness probe에서 사용할 헬스 체크 API를 제공합니다.
"""

from fastapi import APIRouter
from typing import Dict, Any

router = APIRouter()


@router.get("/health")
async def health_check():
    """간단한 헬스 체크 - k8s probe용"""
    return {"status": "ok"}


@router.get("/ready")
async def readiness_check():
    """간단한 준비 상태 체크 - k8s probe용"""
    return {"status": "ready"}