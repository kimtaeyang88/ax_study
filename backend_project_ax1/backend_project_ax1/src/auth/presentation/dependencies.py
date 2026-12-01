from typing import Annotated
from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from auth.application.service import AuthService
from shared.core.exceptions import ForbiddenException, UnauthorizedException
from user.domain.repository import UserRepository
from user.domain.user import User
from user.presentation.dependencies import provide_user_repository

security = HTTPBearer(auto_error=True)

def provide_auth_service() -> AuthService:
    raise NotImplementedError("AuthService 의존성이 주입되지 않았습니다.")


async def require_admin(
    current_user: Annotated[User, Depends(get_current_user)]
) -> User:
    """관리자 권한 인가 체크"""
    if current_user.role != "ADMIN":
        raise ForbiddenException(
            message="관리자 권한이 필요합니다.",
            error_code="ADMIN_PERMISSION_DENIED",
        )
    return current_user