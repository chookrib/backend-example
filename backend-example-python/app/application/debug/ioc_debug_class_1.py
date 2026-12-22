from app.application.debug.ioc_debug_class_2 import IocDebugClass2


class IocDebugClass1:
    """IoC 调试类 1"""

    def __init__(self, class2: IocDebugClass2) -> None:
        self.class2 = class2
