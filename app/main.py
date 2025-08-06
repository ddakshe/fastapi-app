"""
FastAPI 메인 애플리케이션
k8s 환경에서 실행될 FastAPI 애플리케이션의 진입점입니다.
CORS, 미들웨어, 라우터 설정 등을 포함합니다.
"""

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
import time
import logging

from app.api.v1.api import api_router
from app.core.config import settings

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info(f"DEBUG: {settings.DEBUG}")
logger.info(f"ENABLE_DOCS: {settings.ENABLE_DOCS}")

# FastAPI 앱 인스턴스 생성
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="k8s에서 실행되는 FastAPI 샘플 프로젝트",
    openapi_url=f"{settings.API_V1_STR}/openapi.json" if settings.ENABLE_DOCS else None,
    docs_url=f"{settings.API_V1_STR}/docs" if settings.ENABLE_DOCS else None,
    redoc_url=f"{settings.API_V1_STR}/redoc" if settings.ENABLE_DOCS else None,    
)

# 보안을 위한 신뢰할 수 있는 호스트 미들웨어 추가
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["*"] if settings.DEBUG else ["localhost", "127.0.0.1", "*.example.com"]
)


# CORS 미들웨어 설정
cors_origins = settings.get_cors_origins()
if cors_origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in cors_origins],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


@app.middleware("http")
async def add_process_time_header(request: Request, call_next) -> Response:
    """
    요청 처리 시간을 헤더에 추가하는 미들웨어
    
    모니터링과 성능 분석을 위해 각 요청의 처리 시간을 측정합니다.
    """
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response


# 디버깅용 미들웨어 제거 (프로덕션에서는 불필요)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """
    전역 예외 처리기
    
    처리되지 않은 예외를 로깅하고 클라이언트에게 안전한 에러 메시지를 반환합니다.
    """
    logger.error(f"글로벌 예외 발생: {exc}", exc_info=True)
    
    return JSONResponse(
        status_code=500,
        content={
            "detail": "내부 서버 오류가 발생했습니다." if not settings.DEBUG else str(exc)
        }
    )


# API 라우터 포함
app.include_router(api_router, prefix=settings.API_V1_STR)


@app.get("/", tags=["root"])
async def root() -> dict:
    """
    루트 엔드포인트
    
    API 서버가 정상 동작하는지 확인하는 간단한 엔드포인트입니다.
    """
    return {
        "message": f"Welcome to {settings.PROJECT_NAME}",
        "version": settings.VERSION,
        "docs_url": f"{settings.API_V1_STR}/docs" if True else None
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info"
    )