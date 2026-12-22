class IocDebugClass3:
    """IoC 调试类 3"""

    def __init__(self) -> None:
        """不会引起循环依赖的构造函数"""
        pass

    # from app.application.debug.ioc_debug_class_1 import IocDebugClass1
    #
    # def __init__(self, class1: IocDebugClass1):
    #     """会引起循环依赖的构造函数"""
    #     self.class1 = class1
