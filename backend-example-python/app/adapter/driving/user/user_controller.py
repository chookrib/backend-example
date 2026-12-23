import logging

from fastapi import APIRouter, Request

from app.adapter.driving import request_identity_resolver, request_value_resolver
from app.adapter.driving.controller_exception import ControllerException
from app.adapter.driving.result import Result
from app.application.user.user_auth_service import UserAuthService
from app.application.user.user_profile_service import UserProfileService
from app.application.user.query.user_query_handler import UserQueryHandler
from app.ioc_config import ioc_container

logger = logging.getLogger(__name__)
router = APIRouter()

user_auth_service: UserAuthService = ioc_container.resolve(UserAuthService)
user_profile_service: UserProfileService = ioc_container.resolve(UserProfileService)
user_query_handler: UserQueryHandler = ioc_container.resolve(UserQueryHandler)


@router.post("/api/user/register", response_model=None)
async def register(request: Request) -> Result:
    """注册"""
    json_extractor = await request_value_resolver.build_json_extractor(request)
    username = json_extractor.get_string_or_empty("username")
    password = json_extractor.get_string_or_empty("password")
    confirm_password = json_extractor.get_string_or_empty("confirmPassword")
    nickname = json_extractor.get_string_or_empty("nickname")

    if password != confirm_password:
        raise ControllerException("两次输入的密码不一致")

    user_id = await user_profile_service.register(username, password, nickname)
    return Result.ok(data={"id": user_id})


@router.post("/api/user/login", response_model=None)
async def login(request: Request) -> Result:
    """登录"""
    json_extractor = await request_value_resolver.build_json_extractor(request)
    username = json_extractor.get_string_or_empty("username")
    password = json_extractor.get_string_or_empty("password")

    access_token = await user_auth_service.login(username, password)
    return Result.ok(data={"accessToken": access_token})


@router.get("/api/user/profile", response_model=None)
async def profile(request: Request) -> Result:
    """取用户资料"""
    user_id = request_identity_resolver.require_login_user_id(request)
    user_dto = await user_query_handler.query_by_id(user_id)
    if user_dto is None:
        raise ControllerException("用户不存在")

    # return Result.ok(data=user_dto.to_json())
    return Result.ok(data={"profile": user_dto})


@router.post("/api/user/change-password", response_model=None)
async def change_password(request: Request) -> Result:
    """修改密码"""
    user_id = request_identity_resolver.require_login_user_id(request)

    json_extractor = await request_value_resolver.build_json_extractor(request)
    old_password = json_extractor.get_string_or_empty("oldPassword")
    new_password = json_extractor.get_string_or_empty("newPassword")
    confirm_password = json_extractor.get_string_or_empty("confirmPassword")

    if confirm_password != new_password:
        raise ControllerException("两次输入的密码不一致")

    await user_profile_service.change_password(user_id, old_password, new_password)
    return Result.ok()


@router.post("/api/user/change-nickname", response_model=None)
async def change_nickname(request: Request) -> Result:
    """修改昵称"""
    user_id = request_identity_resolver.require_login_user_id(request)

    json_extractor = await request_value_resolver.build_json_extractor(request)
    nickname = json_extractor.get_string_or_empty("nickname")

    await user_profile_service.change_nickname(user_id, nickname)
    return Result.ok()


@router.post("/api/user/send-mobile-code", response_model=None)
async def send_mobile_code(request: Request) -> Result:
    """发送手机验证码"""
    user_id = request_identity_resolver.require_login_user_id(request)

    json_extractor = await request_value_resolver.build_json_extractor(request)
    mobile = json_extractor.get_string_or_empty("mobile")

    await user_profile_service.send_mobile_code(user_id, mobile)
    return Result.ok()


@router.post("/api/user/bind-mobile", response_model=None)
async def bind_mobile(request: Request) -> Result:
    """绑定手机"""
    user_id = request_identity_resolver.require_login_user_id(request)

    json_extractor = await request_value_resolver.build_json_extractor(request)
    mobile = json_extractor.get_string_or_empty("mobile")
    code = json_extractor.get_string_or_empty("code")

    await user_profile_service.bind_mobile(user_id, mobile, code)
    return Result.ok()

@router.post("/api/user/unbind-mobile", response_model=None)
async def unbind_mobile(request: Request) -> Result:
    """解绑手机"""
    user_id = request_identity_resolver.require_login_user_id(request)

    await user_profile_service.unbind_mobile(user_id)
    return Result.ok()

