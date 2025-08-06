"""
크로스 플랫폼 유틸리티 함수들
"""
import os
import platform
from pathlib import Path
from typing import Optional


def get_project_root() -> Path:
    """프로젝트 루트 디렉토리 경로를 반환합니다."""
    return Path(__file__).parent.parent.parent


def is_windows() -> bool:
    """Windows 환경인지 확인합니다."""
    return platform.system().lower() == "windows"


def is_linux() -> bool:
    """Linux 환경인지 확인합니다."""
    return platform.system().lower() == "linux"


def is_macos() -> bool:
    """macOS 환경인지 확인합니다."""
    return platform.system().lower() == "darwin"


def get_env_file_path() -> Optional[Path]:
    """
    환경변수 파일 경로를 반환합니다.
    우선순위: .env.local > .env.development > .env
    """
    project_root = get_project_root()
    
    # 환경별 .env 파일 우선순위
    env_files = [
        project_root / ".env.local",
        project_root / ".env.development", 
        project_root / ".env"
    ]
    
    for env_file in env_files:
        if env_file.exists():
            return env_file
    
    return None


def get_pythonpath() -> str:
    """
    크로스 플랫폼 PYTHONPATH를 반환합니다.
    """
    project_root = get_project_root()
    
    if is_windows():
        # Windows의 경우 현재 PYTHONPATH에 프로젝트 루트 추가
        current_path = os.environ.get("PYTHONPATH", "")
        if current_path:
            return f"{project_root};{current_path}"
        return str(project_root)
    else:
        # Unix 계열 (Linux, macOS)
        current_path = os.environ.get("PYTHONPATH", "")
        if current_path:
            return f"{project_root}:{current_path}"
        return str(project_root)


def setup_pythonpath() -> None:
    """
    PYTHONPATH를 자동으로 설정합니다.
    """
    pythonpath = get_pythonpath()
    os.environ["PYTHONPATH"] = pythonpath


def get_platform_info() -> dict:
    """
    현재 플랫폼 정보를 반환합니다.
    """
    return {
        "system": platform.system(),
        "release": platform.release(),
        "version": platform.version(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "python_version": platform.python_version(),
        "is_windows": is_windows(),
        "is_linux": is_linux(),
        "is_macos": is_macos(),
        "project_root": str(get_project_root()),
        "pythonpath": get_pythonpath()
    }