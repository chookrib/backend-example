# backend-example-python

## 准备工作
- 使用 uv 管理项目，需先安装 uv
- 复制 .env 为 .env.local 并根据需要修改配置

## 检查项目
```shell
uv sync
mypy --strict
```

## 运行项目
```shell
uv sync
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload --env-file .env.local
```


