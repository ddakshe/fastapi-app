"""
보안 관련 유틸리티 모듈
JWT 토큰 생성/검증, 패스워드 해싱 등의 보안 기능을 제공합니다.
"""

from datetime import datetime, timedelta
from typing import Any, Union

from jose import jwt
from passlib.context import CryptContext

from app.core.config import settings

# 패스워드 해싱 컨텍스트 (bcrypt 알고리즘 사용)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def create_access_token(
    subject: Union[str, Any], expires_delta: timedelta = None
) -> str:
    """
    JWT 액세스 토큰 생성
    
    Args:
        subject: 토큰에 포함될 주체 (일반적으로 사용자 ID)
        expires_delta: 토큰 만료 시간 (기본값: 설정값 사용)
    
    Returns:
        생성된 JWT 토큰 문자열
    """
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(
        to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM
    )
    return encoded_jwt


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    평문 패스워드와 해시된 패스워드 비교
    
    Args:
        plain_password: 평문 패스워드
        hashed_password: 해시된 패스워드
    
    Returns:
        패스워드 일치 여부
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    패스워드 해싱
    
    Args:
        password: 평문 패스워드
    
    Returns:
        해시된 패스워드
    """
    return pwd_context.hash(password)