from app.application.application_config import application_config
from app.ioc_container import IocContainer

# ======================================================================================================================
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

from app.application.debug.lock_debug_service import LockDebugService

ioc_container.register(cls=LockDebugService)

# ======================================================================================================================
# 注册 Driven Adapter - Client
from app.application.ext.sms_client import SmsClient
from app.adapter.driven.ext.sms_client_adapter import SmsClientAdapter

ioc_container.register(cls=SmsClient, provider_cls=SmsClientAdapter)

# ======================================================================================================================
# 注册 Driven Adapter - Persistence
from app.adapter.driven.sqlite_adapter import DatabaseAdapter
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

# 调试 IoC 注册，循环依赖会报错
from app.application.debug.ioc_debug_class_1 import IocDebugClass1

ioc_container.register(cls=IocDebugClass1)
