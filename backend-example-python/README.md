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
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --env-file .env.local
```
启动命令中可增加 --reload 参数开启热重载功能，但会造成应用启动失败时不结束应用

## 说明
关于路由返回值类型注解
- mypy -strict 需要为路由方法提供返回值类型注解，mypy 无单独关闭选项，需要每行加 # type: ignore
- FastAPI 要求路由方法返回值类型注解必须为 BaseModel，否则启动报错
- 路由方法返回值类型改为继承 BaseModel 后，全局 jsonable_encoder 转换器失效，且无其他全局转换办法
- 最后采用不继承 BaseModel 的方案，通过路由注解 response_model=None 参数走全局转换
