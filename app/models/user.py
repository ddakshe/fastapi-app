"""
사용자 모델 정의
SQLAlchemy ORM을 사용한 사용자 데이터베이스 모델입니다.
"""

from sqlalchemy import Boolean, Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()


class User(Base):
    """
    사용자 모델
    
    사용자의 기본 정보를 저장하는 데이터베이스 테이블입니다.
    """
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True, comment="사용자 고유 ID")
    email = Column(
        String(255), 
        unique=True, 
        index=True, 
        nullable=False,
        comment="사용자 이메일 주소"
    )
    full_name = Column(String(255), nullable=True, comment="사용자 전체 이름")
    hashed_password = Column(String(255), nullable=False, comment="해시된 패스워드")
    is_active = Column(
        Boolean, 
        default=True, 
        nullable=False,
        comment="사용자 활성 상태"
    )
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        comment="생성 일시"
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        comment="수정 일시"
    )