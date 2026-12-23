import logging

from fastapi import APIRouter, Request

from app.adapter.driving import request_identity_resolver, request_value_resolver
from app.adapter.driving.controller_exception import ControllerException
from app.adapter.driving.result import Result
from app.application.user.user_manage_service import UserManageService
from app.application.user.query.user_query_criteria import UserQueryCriteria
from app.application.user.query.user_query_handler import UserQueryHandler
from app.ioc_config import ioc_container
from app.utility import value_utility

logger = logging.getLogger(__name__)
router = APIRouter()

user_manage_service: UserManageService = ioc_container.resolve(UserManageService)
user_query_handler: UserQueryHandler = ioc_container.resolve(UserQueryHandler)


@router.post("/api/admin/user/list", response_model=None)
async def user_list(request: Request) -> Result:
    """用户列表"""
    await request_identity_resolver.check_admin_permission(request)

    json_extractor = await request_value_resolver.build_json_extractor(request)
    page_num = request_value_resolver.normalize_page_num(json_extractor.get_string_or_empty(["pagination", "pageNum"]))
    page_size = request_value_resolver.normalize_page_size(json_extractor.get_string_or_empty(["pagination", "pageSize"]))

    criteria = UserQueryCriteria()
    criteria.keyword = json_extractor.get_string_or_empty(["criteria", "keyword"])

    sort_options = request_value_resolver.get_sort_options(json_extractor.get_node("sort"))

    total_count = await user_query_handler.query_count(criteria)
    page_num, page_size, total_count = request_value_resolver.normalize_pagination(page_num, page_size, total_count)
    list = await user_query_handler.query_page(page_num, page_size, criteria, sort_options)
    return Result.ok(data={
        # "list": [user.to_json() for user in list],
        "userList": list,
        "pagination": {
            "pageNum": page_num,
            "pageSize": page_size,
            "totalCount": total_count
        }
    })


@router.get("/api/admin/user/get", response_model=None)
async def user_get(request: Request) -> Result:
    """用户详情"""
    await request_identity_resolver.check_admin_permission(request)

    id = value_utility.require_not_blank(request.query_params.get("id"), "缺少 Id 参数")
    user_dto = await user_query_handler.query_by_id(id)
    if user_dto is None:
        raise ControllerException("用户不存在")

    # return Result.ok(data=user_dto.to_json())
    return Result.ok(data={"user": user_dto})


@router.post("/api/admin/user/create", response_model=None)
async def user_create(request: Request) -> Result:
    """创建用户"""
    await request_identity_resolver.check_admin_permission(request)

    json_extractor = await request_value_resolver.build_json_extractor(request)
    username = json_extractor.get_string_or_empty("username")
    password = json_extractor.get_string_or_empty("password")
    nickname = json_extractor.get_string_or_empty("nickname")
    mobile = json_extractor.get_string_or_empty("mobile")
    is_admin = json_extractor.get_bool_or_throw("isAdmin", "是否管理员值无效")

    user_id = await user_manage_service.create_user(username, password, nickname, mobile, is_admin)
    return Result.ok(data={"id": user_id})


@router.post("/api/admin/user/update", response_model=None)
async def user_update(request: Request) -> Result:
    """修改用户"""
    await request_identity_resolver.check_admin_permission(request)

    json_extractor = await request_value_resolver.build_json_extractor(request)
    id = json_extractor.get_string_or_empty("id")
    username = json_extractor.get_string_or_empty("username")
    nickname = json_extractor.get_string_or_empty("nickname")
    mobile = json_extractor.get_string_or_empty("mobile")
    is_admin = json_extractor.get_bool_or_throw("isAdmin", "是否管理员值无效")

    await user_manage_service.update_user(id, username, nickname, mobile, is_admin)
    return Result.ok()


@router.post("/api/admin/user/delete", response_model=None)
async def user_delete(request: Request) -> Result:
    """删除用户"""
    await request_identity_resolver.check_admin_permission(request)

    json_extractor = await request_value_resolver.build_json_extractor(request)
    id = json_extractor.get_not_blank_string_or_throw("id", "用户 Id 不能为空")

    await user_manage_service.delete_user(id)
    return Result.ok()
