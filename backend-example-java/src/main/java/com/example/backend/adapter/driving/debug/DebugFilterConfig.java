package com.example.backend.adapter.driving.debug;

import jakarta.servlet.*;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.boot.web.servlet.FilterRegistrationBean;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.core.Ordered;

import java.io.IOException;
import java.net.InetAddress;

/**
 * 调试端点访问过滤器，仅允许本机访问，有反向代理/网关时，回环限制会被穿透
 * Filter 中的异常不会被 @ExceptionHandler 捕捉，会被 ErrorController 捕捉
 */
@Configuration
public class DebugFilterConfig {

    @Bean
    public FilterRegistrationBean<Filter> debugFilter() {
        FilterRegistrationBean<Filter> registration = new FilterRegistrationBean<>();
        registration.setFilter(new Filter() {
            @Override
            public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
                    throws IOException, ServletException {
                HttpServletRequest req = (HttpServletRequest) request;
                // 判断依据是 TCP 对端地址，不读取 X-Forwarded-For 等可伪造的请求头
                if (!isLoopback(req.getRemoteAddr())) {
                    ((HttpServletResponse) response).sendError(HttpServletResponse.SC_FORBIDDEN);
                    // 返回响应不走 ErrorController
                    // HttpServletResponse httpResponse = (HttpServletResponse) response;
                    // httpResponse.setStatus(HttpServletResponse.SC_FORBIDDEN);
                    // httpResponse.setContentType("application/json;charset=UTF-8");
                    // httpResponse.getWriter().write("{\"code\":-1,\"message\":\"Forbidden\",data:null,success:false}");
                    return;
                }
                chain.doFilter(request, response);
            }

            private boolean isLoopback(String ip) {
                try {
                    return InetAddress.getByName(ip).isLoopbackAddress();
                } catch (Exception ex) {
                    return false;   // 解析失败一律拒绝
                }
            }
        });

        registration.addUrlPatterns("/debug/*");
        registration.setOrder(Ordered.HIGHEST_PRECEDENCE);
        registration.setName("debugFilter");
        return registration;
    }
}