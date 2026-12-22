"""Identifier Utility"""

import uuid

import uuid_utils


def generate_uuid_v4() -> str:
    """生成 UUID v4"""
    return str(uuid.uuid4())


def generate_uuid_v7() -> str:
    """生成 UUID v7"""
    return str(uuid_utils.uuid7())
