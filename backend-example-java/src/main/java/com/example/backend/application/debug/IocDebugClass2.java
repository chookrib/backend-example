package com.example.backend.application.debug;

import org.springframework.stereotype.Component;

/**
 * IoC 调试类 2
 */
@Component
public class IocDebugClass2 {

    private final IocDebugClass3 class3;

    public IocDebugClass2(IocDebugClass3 class3) {
        this.class3 = class3;
    }
}
