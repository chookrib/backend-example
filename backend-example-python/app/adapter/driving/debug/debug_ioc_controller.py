import logging

from fastapi import APIRouter, Request

from app.adapter.driving.result import Result
from app.ioc_config import ioc_container

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/api/debug/ioc", response_model=None)
async def ioc(request: Request) -> Result:
    """查看 IoC 容器中注册实例"""

    # return Result.ok(data={k.__name__:v.__class__.__name__ for k, v in ioc_container._instances.items()})
    return Result.ok(data={k.__name__:type(v).__name__ for k, v in ioc_container._instances.items()})
