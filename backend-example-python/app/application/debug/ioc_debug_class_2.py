from app.application.debug.ioc_debug_class_3 import IocDebugClass3


class IocDebugClass2:
    """IoC 调试类 2"""

    def __init__(self, class3: IocDebugClass3):
        self.class3 = class3
