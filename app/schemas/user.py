"""
사용자 관련 Pydantic 스키마
API 요청/응답 데이터 검증 및 직렬화를 위한 스키마를 정의합니다.
"""

from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    """사용자 기본 스키마"""
    email: EmailStr = Field(..., description="사용자 이메일 주소")
    full_name: Optional[str] = Field(None, description="사용자 전체 이름")


class UserCreate(UserBase):
    """사용자 생성 스키마"""
    password: str = Field(..., min_length=6, description="사용자 패스워드 (최소 6자)")


class UserLogin(BaseModel):
    """사용자 로그인 스키마"""
    email: EmailStr = Field(..., description="로그인 이메일")
    password: str = Field(..., description="로그인 패스워드")


class UserResponse(UserBase):
    """사용자 응답 스키마"""
    id: int = Field(..., description="사용자 고유 ID")
    is_active: bool = Field(True, description="사용자 활성 상태")
    
    class Config:
        """Pydantic 설정"""
        from_attributes = True


class Token(BaseModel):
    """JWT 토큰 스키마"""
    access_token: str = Field(..., description="JWT 액세스 토큰")
    token_type: str = Field("bearer", description="토큰 타입")