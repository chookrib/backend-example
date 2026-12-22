package com.example.backend.application;

import com.example.backend.utility.ValueUtility;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.ApplicationContext;
import org.springframework.stereotype.Component;

/**
 * Application Config
 */
@Component
public class ApplicationConfig {

    private final ApplicationContext applicationContext;
    private final String appName;
    private final String appEnv;

    public ApplicationConfig(
            ApplicationContext applicationContext,
            @Value("${app.name:}") String appName,
            @Value("${app.env:}") String appEnv) {
        this.applicationContext = applicationContext;
        this.appName = ValueUtility.requireNotBlank(appName, "未配置 app.name");
        this.appEnv = ValueUtility.requireNotBlank(appEnv, "未配置 app.env");
    }

    /**
     * 应用名称
     */
    public String getAppName() {
        return appName;
    }

    /**
     * 应用运行环境
     */
    public String getAppEnv() {
        return appEnv;
    }

    /**
     * 是否为开发模式
     */
    public boolean isDevMode() {
        return appEnv.equalsIgnoreCase("dev") ||
                appEnv.equalsIgnoreCase("development") ||
                appEnv.equalsIgnoreCase("local");
    }

    // /**
    //  * 获取 Spring 容器中的 Bean
    //  */
    // public <T> T getBean(Class<T> clazz) {
    //     if (applicationContext == null)
    //         throw new ApplicationException("没有提供 ApplicationContext");
    //     try {
    //         return applicationContext.getBean(clazz);
    //     } catch (org.springframework.beans.factory.NoSuchBeanDefinitionException ex) {
    //         throw new ApplicationException("ApplicationContext 中没有注册 %s".formatted(clazz), ex);
    //     }
    // }
}
