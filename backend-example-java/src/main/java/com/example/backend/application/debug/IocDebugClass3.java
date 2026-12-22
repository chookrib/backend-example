package com.example.backend.application.debug;

import org.springframework.stereotype.Component;

/**
 * IoC 调试类 3
 */
@Component
public class IocDebugClass3 {

    /**
     * 不会引起循环依赖的构造函数
     */
    public IocDebugClass3() {
    }

   // private final IocDebugClass1 class1;
   //
   // /**
   //  * 会引起循环依赖的构造函数
   //  */
   // public IocDebugClass3(IocDebugClass1 class1) {
   //     this.class1 = class1;
   // }
}
