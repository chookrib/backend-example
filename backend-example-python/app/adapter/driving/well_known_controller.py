import logging
import os
import subprocess
from datetime import datetime

from fastapi import APIRouter, Response

from app.utility import value_utility

logger = logging.getLogger(__name__)
router = APIRouter()

start_time: datetime = datetime.now()

_git_commit_id: str | None = None


def get_git_commit_id() -> str:
    global _git_commit_id
    if _git_commit_id is None:
        _git_commit_id = _get_git_commit_id()
    return "" if _git_commit_id is None else _git_commit_id


def _get_git_commit_id() -> str:
    """获取 git 仓库 HEAD 短哈希，获取失败（非 git 目录、未安装 git 等）返回空串"""
    try:
        return subprocess.check_output(
            ["git", "log", "-1", "--pretty=format:%h"],
            encoding="utf-8",
            timeout=5
        ).strip()
    except Exception:
        return ""


@router.get("/.well-known/metadata")
def metadata() -> Response:
    """应用信息，显示非涉密信息"""
    return Response(
        content=("Git-Commit-Id-Abbrev: " + get_git_commit_id() + os.linesep +
                 "Start-Time: " + value_utility.format_datetime(start_time)),
        media_type="text/plain")


@router.get("/.well-known/metadata.json")
def metadata_json() -> dict[str, str]:
    """应用信息，显示非涉密信息，JSON格式"""
    return {
        "gitCommitIdAbbrev": get_git_commit_id(),
        "startTime": value_utility.format_datetime(start_time)
    }
