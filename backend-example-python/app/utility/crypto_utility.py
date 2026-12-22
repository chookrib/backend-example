import base64
import hashlib
from datetime import datetime
from typing import Any

from jose import jwt

from app.utility.utility_exception import UtilityException


def jwt_encode(payload: dict[str, Any] | None, secret: str, expires_at: datetime) -> str:
    """JWT 编码"""
    claims = dict(payload) if payload else {}   # 复制一份
    claims["exp"] = int(datetime.timestamp(expires_at))
    return jwt.encode(claims=claims, key=secret, algorithm="HS256")


def jwt_decode(token: str, secret: str) -> dict[str, Any]:
    """JWT 解码"""
    try:
        payload = jwt.decode(token=token, key=secret, algorithms=["HS256"])
    except Exception as ex:
        raise UtilityException("JWT 解码失败") from ex
    # jwt.decode 时会判断 exp 是否过期
    # if "exp" not in payload or datetime.fromtimestamp(payload["exp"]) < datetime.now():
    #     raise UtilityException("JWT 已过期")
    return payload


def base64_encode(text: str) -> str:
    """BASE64 编码"""
    return base64.b64encode(text.encode('utf-8')).decode('utf-8')


def base64_decode(base64_text: str) -> str:
    """BASE64 解码"""
    padding = '=' * (-len(base64_text) % 4)
    return base64.b64decode((base64_text + padding).encode('utf-8')).decode('utf-8')


def md5_encode(text: str) -> str:
    """MD5 编码"""
    return hashlib.md5(text.encode('utf-8')).hexdigest()
