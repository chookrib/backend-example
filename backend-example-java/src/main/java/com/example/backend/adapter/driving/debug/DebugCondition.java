package com.example.backend.adapter.driving.debug;

import org.springframework.context.annotation.Condition;
import org.springframework.context.annotation.ConditionContext;
import org.springframework.core.type.AnnotatedTypeMetadata;

/**
 * Debug Controller 条件
 */
public class DebugCondition implements Condition {
    @Override
    public boolean matches(ConditionContext context, AnnotatedTypeMetadata metadata) {
        // 与 ApplicationConfig.isDevMode 一致
        String env = context.getEnvironment().getProperty("app.env", "");
        return env.equalsIgnoreCase("dev") ||
                env.equalsIgnoreCase("development") ||
                env.equalsIgnoreCase("local");
    }
}