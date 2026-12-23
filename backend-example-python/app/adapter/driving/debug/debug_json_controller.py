import logging

from fastapi import APIRouter, Request

from app.adapter.driving.result import Result
from app.utility.json_extractor import JsonExtractor
from app.utility import json_utility

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/api/debug/json/serialize", response_model=None)
async def serialize(request: Request) -> Result:
    return Result.ok(data={
        "serializeNone": json_utility.serialize(None),
        "serializeStringBlank": json_utility.serialize(""),
        "serializeStringEnglish": json_utility.serialize("English"),
        "serializeStringChinese": json_utility.serialize("中文"),
    })

@router.get("/api/debug/json/deserialize", response_model=None)
async def deserialize(request: Request) -> Result:
    return Result.ok(data={
        # "deserializeNone": json_utility.deserialize(None),  # 反序列化 JSON 失败
        # "deserializeStringBlank": json_utility.deserialize(""), # 反序列化 JSON 失败
        # "deserializeStringBlankType": type(json_utility.deserialize("")).__name__,
        "deserializeStringNull": json_utility.deserialize("null"),  # None
    })

@router.get("/api/debug/json/extractor", response_model=None)
async def extractor(request: Request) -> Result:
    json_string = """
                {
                    "1": {
                        "1_1": "1-1",
                        "1_2": "1-2"
                    },
                    "2":{
                        "2_1": 21,
                        "2_2": 22
                    },
                    "3": ["31", 32]
                }
                """
    json_extractor = JsonExtractor(json_string)
    return Result.ok(data={
        "1": json_extractor.get_string_or_empty("1"),
        "2": json_extractor.get_string_or_empty(["1", "1_1"]),
        "3": json_extractor.get_string_or_empty(["1", "1_1", "1_1_1"]),
        "4": json_extractor.get_string_or_empty(["2", "2_1"]),
        "5": json_extractor.get_string_list("3")
    })
