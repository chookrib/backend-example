from starlette.requests import Request

from app.adapter.driving.no_permission_exception import NoPermissionException
from app.adapter.driving.not_login_exception import NotLoginException
from app.application.user.query.user_query_handler import UserQueryHandler
from app.application.user.user_auth_service import UserAuthService
from app.ioc_container import ioc_container
from app.utility import value_utility

user_auth_service: UserAuthService = ioc_container.resolve(UserAuthService)
user_query_handler: UserQueryHandler = ioc_container.resolve(UserQueryHandler)


def get_login_user_id(request: Request) -> str:
    """获取登录用户 Id，未登录返回空字符串"""
    access_token = request.headers.get("Access-Token", "")
    return user_auth_service.get_login_user_id(access_token)


def require_login_user_id(request: Request) -> str:
    """获取登录用户 Id，未登录抛出异常"""
    user_id = get_login_user_id(request)
    if value_utility.is_blank(user_id):
        raise NotLoginException()
    return user_id


async def check_admin_permission(request: Request) -> None:
    """判断管理员权限"""
    user_id = require_login_user_id(request)
    user_dto = await user_query_handler.query_by_id(user_id)
    if user_dto is None or not user_dto.is_admin:
        raise NoPermissionException()
