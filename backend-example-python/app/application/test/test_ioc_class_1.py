from app.application.test.test_ioc_class_2 import TestIocClass2


class TestIocClass1:
    """IoC 测试类 1"""

    def __init__(self, class2: TestIocClass2) -> None:
        self.class2 = class2
