import logging

from fastapi import APIRouter, Request

from app.adapter.driving import request_value_resolver
from app.adapter.driving.result import Result
from app.utility import crypto_utility, json_utility, value_utility

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/api/debug/crypto/jwt-encode", response_model=None)
async def jwt_encode(request: Request) -> Result:
    """JWT 编码"""
    json_extractor = await request_value_resolver.build_json_extractor(request)
    secret = json_extractor.get_not_blank_string_or_throw("secret", "密钥不能为空")
    expires_at = json_extractor.get_datetime_or_throw("expiresAt", "到期时间无效")
    payload = json_extractor.get_node("payload")
    token = crypto_utility.jwt_encode(payload, secret, expires_at)
    return Result.ok(data={"token": token})

@router.post("/api/debug/crypto/jwt-decode", response_model=None)
async def jwt_decode(request: Request) -> Result:
    """JWT 解码"""
    json_extractor = await request_value_resolver.build_json_extractor(request)
    secret = json_extractor.get_not_blank_string_or_throw("secret", "密钥不能为空")
    token = json_extractor.get_not_blank_string_or_throw("token", "令牌不能为空")
    payload = crypto_utility.jwt_decode(token, secret)

    header_decoded = ""
    payload_decoded = ""
    token_parts = token.split('.')
    if len(token_parts) > 1:
        header_decoded = crypto_utility.base64_decode(token_parts[0])
    if len(token_parts) > 2:
        payload_decoded = crypto_utility.base64_decode(token_parts[1])

    return Result.ok(data={
        "payload": json_utility.serialize(payload),
        "headerDecoded": header_decoded,
        "payloadDecoded": payload_decoded,
    })

@router.get("/api/debug/crypto/base64-encode", response_model=None)
def base64_encode(request: Request) -> Result:
    """BASE64 编码"""
    text = value_utility.empty_if_none(request.query_params.get("text"))
    base64 = crypto_utility.base64_encode(text)
    return Result.ok(data={"base64": base64})

@router.get("/api/debug/crypto/base64-decode", response_model=None)
def base64_decode(request: Request) -> Result:
    """BASE64 解码"""
    base64 = value_utility.empty_if_none(request.query_params.get("base64"))
    text = crypto_utility.base64_decode(base64)
    return Result.ok(data={"text": text})

@router.get("/api/debug/crypto/md5-encode", response_model=None)
def md5_encode(request: Request) -> Result:
    """MD5 编码"""
    text = value_utility.empty_if_none(request.query_params.get("text"))
    md5 = crypto_utility.md5_encode(text)
    return Result.ok(data={"md5": md5})


