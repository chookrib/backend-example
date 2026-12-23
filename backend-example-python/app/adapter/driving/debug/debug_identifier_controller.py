import logging

from fastapi import APIRouter

from app.adapter.driving.result import Result
from app.utility import identifier_utility

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/api/debug/identifier/uuidv4", response_model=None)
def uuidv4() -> Result:
    return Result.ok(data=[identifier_utility.generate_uuid_v4() for _ in range(10)])


@router.get("/api/debug/identifier/uuidv7", response_model=None)
def uuidv7() -> Result:
    return Result.ok(data=[identifier_utility.generate_uuid_v7() for _ in range(10)])
