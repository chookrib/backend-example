package com.example.backend;

import com.example.backend.application.ApplicationConfig;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.ConfigurableApplicationContext;
import org.springframework.core.env.ConfigurableEnvironment;

import java.util.LinkedHashSet;
import java.util.Map;
import java.util.Properties;
import java.util.Set;

@SpringBootApplication
public class Application {

    private static final Logger logger = LoggerFactory.getLogger(Application.class);

    public static void main(String[] args) {
        ConfigurableApplicationContext context = SpringApplication.run(Application.class, args);

        ApplicationMetadata metadata = context.getBean(ApplicationMetadata.class);
        Properties props = metadata.getManifestProperties();
        logger.info("File-Name: {} Build-Time: {} Git-Commit-Id-Abbrev: {}",
                metadata.getFileName(),
                props.getProperty("Build-Time", ""),
                props.getProperty("Git-Commit-Id-Abbrev", ""));

        ApplicationConfig applicationConfig = context.getBean(ApplicationConfig.class);
        // 仅在开发环境打印配置，不记录日志
        if (applicationConfig.isDevMode()) {
            // 先收集再打印，直接打印会重复打印多个配置文件中的配置
            ConfigurableEnvironment environment = context.getEnvironment();
            Set<String> allKeys = new LinkedHashSet<>(); // 保持插入顺序
            environment.getPropertySources().forEach(propertySource -> {
                if (propertySource.getSource() instanceof Map) {
                    ((Map<?, ?>) propertySource.getSource()).keySet().stream()
                            .map(Object::toString)
                            .forEach(allKeys::add);
                }
            });
            // 打印
            allKeys.forEach(key -> {
                String value = environment.getProperty(key);
                // 可选：过滤掉 null 或敏感信息
                if (value != null) {
                    System.out.println(key + " = " + value);
                }
            });
        }

        // context.getEnvironment().getProperty("app.name", "")
        logger.info("应用启动完成: {} {}", applicationConfig.getAppName(), applicationConfig.getAppEnv());
    }
}
