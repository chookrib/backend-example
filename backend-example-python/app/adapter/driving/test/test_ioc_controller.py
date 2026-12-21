import logging

from fastapi import APIRouter, Request

from app.adapter.driving.result import Result
from app.ioc_container import ioc_container

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/api/test/ioc")
async def test_ioc(request: Request) -> Result:
    """查看 IoC 容器中注册实例"""

    return Result.ok(data={key.__name__:"" for key, value in ioc_container._instances})
