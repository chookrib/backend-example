package com.example.backend.application.debug;

import org.springframework.stereotype.Component;

/**
 * IoC 调试类 1
 */
@Component
public class IocDebugClass1 {

    private final IocDebugClass2 service2;

    public IocDebugClass1(IocDebugClass2 service2) {
        this.service2 = service2;
    }
}
