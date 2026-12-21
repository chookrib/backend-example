import inspect
import logging
from typing import TypeVar, Any, cast, overload

from app.application.application_config import application_config

logger = logging.getLogger(__name__)

T = TypeVar("T")


class IocContainer:
    """依赖注入容器"""

    def __init__(self) -> None:
        # 使用 object 或 Any 都可以，这里用 object 更严谨，但配合 cast 使用
        self._instances: dict[type, object] = {}

    # # ==================================================================================================================
    # # Overload 1: 注册具体类 (cls 是具体类，provider_cls 为空或同类型)
    # # 此时 T 绑定为具体类本身
    # # ==================================================================================================================
    # @overload
    # def register(self, cls: type[T], provider_cls: None = None) -> T:
    #     ...
    #
    # # ==================================================================================================================
    # # Overload 2: 注册抽象接口/基类 (cls 是抽象类，provider_cls 是其具体子类)
    # # 此时返回类型应该是 provider_cls 的类型，但为了简化，我们通常希望调用者能拿到 T (即 cls 的类型)
    # # 注意：在 Python 类型系统中，如果 A 继承 B，B 的实例可以赋值给 B。
    # # 所以即使 provider_cls 是 AsyncioLockService，它也是 LockService 的子类，可以返回为 LockService (T)
    # # 关键是如何让 mypy 接受传入抽象类作为 cls
    # # ==================================================================================================================
    # @overload
    # def register(self, cls: type[T], provider_cls: type[U]) -> T:
    #     ...

    def register(self, cls: type, provider_cls: type | None = None) -> Any:
        """
        注册一个类到容器中。

        注意：此方法返回 Any。
        虽然我们在运行时知道返回的是具体实例，但静态类型检查器 (Mypy)
        无法安全地推断“抽象类输入 -> 具体子类输出”的 TypeVar 关系。
        因此，我们在此处不承诺具体的返回类型 T，而是返回 Any。

        用户应通过 resolve() 方法获取类型安全的实例。

        :param cls: 要注册的接口或基类
        :param provider_cls: 可选的实现类。如果提供，则实例化 provider_cls；否则实例化 cls
        :return: 实例化的对象
        """
        cls_text = f"{cls.__name__}{', ' + provider_cls.__name__ if provider_cls else ''}"

        # 验证逻辑
        if provider_cls is not None:
            if not issubclass(provider_cls, cls):
                raise TypeError(f"注册 {cls_text} 异常: {provider_cls.__name__} 必须继承自 {cls.__name__}")
            if inspect.isabstract(provider_cls):
                raise TypeError(f"注册 {cls_text} 异常: {provider_cls.__name__} 是抽象类, 无法实例化")
        else:
            if inspect.isabstract(cls):
                raise TypeError(f"注册 {cls_text} 异常: {cls.__name__} 是抽象类，无法实例化")

        # 检查是否已存在
        if cls in self._instances:
            # 需注册的类有可能在构造函数参数实例化时已经构造，故不能判断重复
            # raise TypeError(f"注册 {cls_text} 异常: {cls.__name__} 不能重复注册")
            if application_config.is_app_env_dev():
                logger.info(f"注册 {cls_text}: IoC 容器已存在 {cls.__name__} 实例，跳过注册")
            # 直接返回，因为函数签名是 Any，不需要 cast
            return self._instances[cls]
        else:
            if application_config.is_app_env_dev():
                logger.info(f"注册 {cls_text}: 准备实例化 >>>")

        # 如果 provider_cls 本身已经作为独立类注册过，直接复用其实例
        if provider_cls is not None and provider_cls in self._instances:
            existing_instance = self._instances[provider_cls]
            self._instances[cls] = existing_instance
            if application_config.is_app_env_dev():
                logger.info(f"<<< IoC 容器已存在 {provider_cls.__name__} 实例，完成注册")
            return existing_instance

        # target_cls = provider_cls or cls
        target_cls = provider_cls if provider_cls is not None else cls
        # 递归解析依赖并实例化
        # sig = inspect.signature(target_cls.__init__)
        # 使用 inspect.signature(target_cls) 而不是 target_cls.__init__
        # inspect.signature 可以接受类或可调用对象，类型更安全
        sig = inspect.signature(target_cls)
        kwargs: dict[str, Any] = {}
        path = [target_cls]
        for name, param in sig.parameters.items():
            # *args 和 **kwargs 不需要处理
            if name == 'self' or param.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD):
                continue

            # 获取参数注解类型
            param_cls = param.annotation
            if param_cls is inspect.Parameter.empty:
                raise TypeError(f"{target_cls.__name__} __init__ 方法参数 {name} 缺少类型注解")

            # 递归注册依赖
            kwargs[name] = self._register_param(name, param_cls, path)

        instance = target_cls(**kwargs)
        # 存入容器，以接口 cls 为 key 存储
        self._instances[cls] = instance

        # 如果 provider_cls 和 cls 不同，将 provider_cls 实例添加到实例字典，避免重复实例化
        # if not target_cls in self._instances:
        #     self._instances[target_cls] = instance
        if provider_cls is not None and provider_cls not in self._instances:
            self._instances[provider_cls] = instance

        if application_config.is_app_env_dev():
            logger.info(f"<<< 成功实例化 {target_cls.__name__}，完成注册")

        return instance

    def _register_param(self, param_name: str, param_cls: type, path: list[type]) -> Any:
        """递归解析依赖参数。返回 Any 以避免 TypeVar 绑定问题"""

        # # python 循环依赖会自已抛异常，无需进行判断
        # if param_cls in path:
        #     raise TypeError(f"检测到循环依赖: {' -> '.join([c.__name__ for c in path + [param_cls]])}")

        param_text_prefix = f"{' ' * 4 * len(path)}"
        param_text = f"{param_text_prefix}参数 {param_name} 类型 {param_cls.__name__}"
        if param_cls in self._instances:
            if application_config.is_app_env_dev():
                logger.info(f"{param_text} 在 IoC 容器中已存在实例，直接使用")
            return self._instances[param_cls]

        if inspect.isabstract(param_cls):
            raise TypeError(f"{param_text} 是抽象类，无法实例化")

        # sig = inspect.signature(param_cls.__init__)
        # 使用 inspect.signature(param_cls) 而不是 param_cls.__init__
        sig = inspect.signature(param_cls)
        kwargs: dict[str, Any] = {}

        if application_config.is_app_env_dev():
            logger.info(f"{param_text} 准备实例化 >>>")

        path.append(param_cls)
        try:
            for name, param in sig.parameters.items():
                # *args 和 **kwargs 不需要处理
                if name == 'self' or param.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD):
                    continue

                dep_cls = param.annotation
                if dep_cls is inspect.Parameter.empty:
                    raise TypeError(f"{param_cls.__name__} __init__ 方法参数 {name} 缺少类型注解")

                # 递归调用
                kwargs[name] = self._register_param(name, dep_cls, path)
        finally:
            path.pop()

        if application_config.is_app_env_dev():
            logger.info(f"{param_text_prefix}<<< 参数 {param_name} 类型 {param_cls.__name__} 成功实例化并加入IoC容器")

        instance = param_cls(**kwargs)

        # 将 param_cls 实例添加到实例字典，避免重复实例化
        if param_cls not in self._instances:
            self._instances[param_cls] = instance

        return instance

    # @overload
    # def resolve(self, cls: type[T]) -> T:
    #     ...
    #
    # @overload
    # def resolve(self, cls: ABCMeta) -> Any:
    #     ...

    def resolve(self, cls: type) -> Any:
        """根据类型获取实例。返回 Any，调用者需自行断言类型。"""
        if cls not in self._instances:
            raise TypeError(f"{cls.__name__} 未注册")

        # 直接返回，不需要 cast，因为签名就是 Any
        return self._instances[cls]


# 实例化容器
ioc_container: IocContainer = IocContainer()

# 注册接口有顺序要求，接口的实现类构造函数参数中依赖的接口必须先注册
# 注册非接口类没有顺序要求，会自动递归注册

# ======================================================================================================================
# 注册锁 Service
from app.application.sys.lock.lock_service import LockService

if application_config.APP_LOCK_SERVICE == "asyncio":
    from app.application.sys.lock.asyncio_lock_service import AsyncioLockService

    ioc_container.register(cls=LockService, provider_cls=AsyncioLockService)
elif application_config.APP_LOCK_SERVICE == "redis":
    from app.application.sys.lock.redis_lock_service import RedisLockService

    ioc_container.register(cls=LockService, provider_cls=RedisLockService)
else:
    raise ValueError(f"APP_LOCK_SERVICE 配置错误")

from app.application.test.test_lock_service import TestLockService

ioc_container.register(cls=TestLockService)

# ======================================================================================================================
# 注册 Driven Adapter - Client
from app.application.ext.sms_client import SmsClient
from app.adapter.driven.ext.sms_client_adapter import SmsClientAdapter

ioc_container.register(cls=SmsClient, provider_cls=SmsClientAdapter)

# ======================================================================================================================
# 注册 Driven Adapter - Persistence
from app.adapter.driven.database_adapter import DatabaseAdapter
from app.application.user.repository.user_repository import UserRepository
from app.application.user.query.user_query_handler import UserQueryHandler
from app.adapter.driven.user.user_persistence_adapter import UserPersistenceAdapter

ioc_container.register(cls=DatabaseAdapter)
ioc_container.register(cls=UserRepository, provider_cls=UserPersistenceAdapter)
ioc_container.register(cls=UserQueryHandler, provider_cls=UserPersistenceAdapter)

# ======================================================================================================================
# 注册 Application Service
from app.application.user.user_auth_service import UserAuthService
from app.application.user.user_profile_service import UserProfileService
from app.application.user.user_manage_service import UserManageService

ioc_container.register(cls=UserAuthService)
ioc_container.register(cls=UserProfileService)
ioc_container.register(cls=UserManageService)

# 测试IoC注册，循环依赖会报错
from app.application.test.test_ioc_class_1 import TestIocClass1

ioc_container.register(cls=TestIocClass1)

# for k, v in ioc_container._instances.items():
#     print(f"{k}: {v}")
