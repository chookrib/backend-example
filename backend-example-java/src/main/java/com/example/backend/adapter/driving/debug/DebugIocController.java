package com.example.backend.adapter.driving.debug;

import com.example.backend.adapter.driving.Result;
import com.example.backend.utility.ValueUtility;
import org.springframework.beans.factory.config.ConfigurableListableBeanFactory;
import org.springframework.context.ApplicationContext;
import org.springframework.context.annotation.Conditional;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

/**
 * 调试 IoC Controller
 */
@RestController
@Conditional(DebugCondition.class)
public class DebugIocController {

    private final ApplicationContext applicationContext;
    private final ConfigurableListableBeanFactory beanFactory;

    public DebugIocController(
            ApplicationContext applicationContext,
            ConfigurableListableBeanFactory beanFactory
    ){
        this.applicationContext = applicationContext;
        this.beanFactory = beanFactory;
    }

    /**
     * 列出所有 Bean
     */
    @GetMapping("/debug/ioc/beans")
    public Result beans() {
        // 获取所有 Bean 的名称
        String[] beanNames = applicationContext.getBeanDefinitionNames();

        ValueUtility.LinkedHashMapBuilder<String, String> map = ValueUtility.LinkedHashMapBuilder.of();
        for (String name : beanNames) {
            Object bean = applicationContext.getBean(name);
            map.put(name, bean.getClass().getName());
        }

        return Result.okData(map.build());
    }


    /**
     *  列出所有 Bean，更详细信息 Bean 的 作用域（scope）、是否单例
     */
    @GetMapping("/debug/ioc/beans-detail")
    public Result beansDetail() {
        String[] beanNames = beanFactory.getBeanDefinitionNames();

        ValueUtility.LinkedHashMapBuilder<String, String> map = ValueUtility.LinkedHashMapBuilder.of();
        for (String name : beanNames) {
            String detail = "";
            if (beanFactory.containsBeanDefinition(name)) {
                var definition = beanFactory.getBeanDefinition(name);
                String className = definition.getBeanClassName();
                boolean singleton = definition.isSingleton();
                detail = "Name: %s | Class: %s | Singleton: %b".formatted(name, className, singleton);
            }
            map.put(name, detail);
        }

        return Result.okData(map.build());
    }
}
