"""
사용자 관련 API 엔드포인트
사용자 생성, 조회, 인증 등의 기능을 제공합니다.
"""

from typing import List, Any
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.schemas.user import UserCreate, UserResponse, UserLogin, Token
from app.core.security import create_access_token, verify_password, get_password_hash

router = APIRouter()
security = HTTPBearer()

# 임시 메모리 저장소 (실제 환경에서는 데이터베이스 사용)
fake_users_db = {}


@router.post("/users", response_model=UserResponse, tags=["users"])
async def create_user(user: UserCreate) -> Any:
    """
    새 사용자 생성
    
    Args:
        user: 사용자 생성 정보
    
    Returns:
        생성된 사용자 정보
    
    Raises:
        HTTPException: 이미 존재하는 이메일인 경우
    """
    if user.email in fake_users_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="이미 등록된 이메일입니다."
        )
    
    hashed_password = get_password_hash(user.password)
    user_data = {
        "id": len(fake_users_db) + 1,
        "email": user.email,
        "full_name": user.full_name,
        "hashed_password": hashed_password,
        "is_active": True
    }
    
    fake_users_db[user.email] = user_data
    
    return UserResponse(
        id=user_data["id"],
        email=user_data["email"],
        full_name=user_data["full_name"],
        is_active=user_data["is_active"]
    )


@router.post("/login", response_model=Token, tags=["users"])
async def login_user(user_credentials: UserLogin) -> Any:
    """
    사용자 로그인
    
    Args:
        user_credentials: 로그인 정보 (이메일, 패스워드)
    
    Returns:
        JWT 액세스 토큰
    
    Raises:
        HTTPException: 인증 실패 시
    """
    user = fake_users_db.get(user_credentials.email)
    
    if not user or not verify_password(user_credentials.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="이메일 또는 패스워드가 올바르지 않습니다.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(subject=user["id"])
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.get("/users", response_model=List[UserResponse], tags=["users"])
async def get_users(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> Any:
    """
    사용자 목록 조회 (인증 필요)
    
    Args:
        credentials: JWT 토큰 인증 정보
    
    Returns:
        사용자 목록
    """
    # 실제 환경에서는 JWT 토큰 검증 로직 추가 필요
    users = [
        UserResponse(
            id=user["id"],
            email=user["email"],
            full_name=user["full_name"],
            is_active=user["is_active"]
        )
        for user in fake_users_db.values()
    ]
    
    return users