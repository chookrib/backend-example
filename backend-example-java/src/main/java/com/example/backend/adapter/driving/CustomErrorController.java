package com.example.backend.adapter.driving;

import jakarta.servlet.RequestDispatcher;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.boot.web.servlet.error.ErrorController;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

/**
 * 自定义 ErrorController 处理最终未能成功生成正常响应的请求
 * 可处理 Filter 异常
 */
@RestController
public class CustomErrorController implements ErrorController {

    /**
     * Spring Boot 内部强制要求 ErrorController必须处理 /error 这个路径
     */
    @RequestMapping("/error")
    public Result handleError(HttpServletRequest request) {
        Integer statusCode = (Integer) request.getAttribute(RequestDispatcher.ERROR_STATUS_CODE);
        String message = (String) request.getAttribute(RequestDispatcher.ERROR_MESSAGE);

        return Result.error(ResultCodeConstants.ERROR_DEFAULT, message);
    }

    // @RequestMapping("/error")
    // public Map<String, Object> handleError(HttpServletRequest request) {
    //     Integer statusCode = (Integer) request.getAttribute(RequestDispatcher.ERROR_STATUS_CODE);
    //     String message = (String) request.getAttribute(RequestDispatcher.ERROR_MESSAGE);
    //
    //     return Map.of(
    //             "code", statusCode != null ? statusCode : 500,
    //             "message", message != null ? message : "Internal Server Error"
    //     );
    // }
}
