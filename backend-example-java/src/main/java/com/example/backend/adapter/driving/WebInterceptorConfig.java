package com.example.backend.adapter.driving;

import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.lang.NonNull;
import org.springframework.web.servlet.HandlerInterceptor;
import org.springframework.web.servlet.config.annotation.InterceptorRegistry;
import org.springframework.web.servlet.config.annotation.WebMvcConfigurer;

/**
 * Web 拦截器配置
 */
@Configuration
public class WebInterceptorConfig implements WebMvcConfigurer {

    @Override
    public void addInterceptors(InterceptorRegistry registry) {

        // registry.addInterceptor(getAccessTokenInterceptor())
        //         .addPathPatterns("/**")
        //         .excludePathPatterns("/img/**")
        //         .excludePathPatterns("/js/**")
        //         .excludePathPatterns("/css/**")
        //         .excludePathPatterns("/**/*.html")
        // ;

        // registry.addInterceptor(getAccessTokenInterceptor())
        //         .addPathPatterns("/api/**")
        //         .excludePathPatterns("/api/user/register")
        //         .excludePathPatterns("/api/user/login")
        // ;
    }

    @Bean
    public AccessTokenInterceptor getAccessTokenInterceptor() {
        return new AccessTokenInterceptor();
    }

    /**
     * AccessToken 验证拦截器
     */
    public class AccessTokenInterceptor implements HandlerInterceptor {

        @Override
        public boolean preHandle(
                HttpServletRequest request, @NonNull HttpServletResponse response, @NonNull Object handler
        ) {
            // String accessToken = request.getHeader("Access-Token");
            //
            // if (ValueUtility.isBlank(accessToken)) {
            //     throw new NotLoginException();
            // }
            // request.setAttribute("accessToken", accessToken);

            return true;
        }
    }
}
