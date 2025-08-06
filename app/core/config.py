"""
애플리케이션 설정 관리 모듈
환경 변수를 통한 설정 관리로 보안성과 유연성을 높였습니다.
"""

from typing import List, Optional

from pydantic import ConfigDict
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    애플리케이션 전역 설정 클래스
    
    환경 변수를 통해 설정 값들을 주입받아 관리합니다.
    프로덕션, 개발, 테스트 환경별로 다른 설정을 사용할 수 있습니다.
    """
    
    # 기본 애플리케이션 설정
    PROJECT_NAME: str = "FastAPI K8s Sample"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # 보안 설정
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8  # 8일
    ALGORITHM: str = "HS256"
    
    # CORS 설정 (문자열로 받아서 파싱)
    BACKEND_CORS_ORIGINS_STR: str = ""
    
    def get_cors_origins(self) -> List[str]:
        """CORS origins를 리스트로 반환"""
        if not self.BACKEND_CORS_ORIGINS_STR:
            return []
        return [origin.strip() for origin in self.BACKEND_CORS_ORIGINS_STR.split(",") if origin.strip()]
    
    # 데이터베이스 설정
    DATABASE_URL: Optional[str] = "postgresql://user:password@localhost/test_fastapi"
    
    # Redis 설정
    REDIS_URL: Optional[str] = "redis://localhost:6379"
    
    # 환경 설정
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    ENABLE_DOCS: bool = True  # 문서 활성화 별도 설정
    
    model_config = ConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore"
    )


# 전역 설정 인스턴스
settings = Settings()