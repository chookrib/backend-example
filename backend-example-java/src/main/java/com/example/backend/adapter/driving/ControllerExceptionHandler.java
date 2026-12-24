package com.example.backend.adapter.driving;

import com.example.backend.adapter.AdapterException;
import com.example.backend.application.ApplicationConfig;
import com.example.backend.application.ApplicationException;
import com.example.backend.application.sys.lock.LockException;
import com.example.backend.domain.DomainException;
import com.example.backend.utility.UtilityException;
import jakarta.servlet.http.HttpServletResponse;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

/**
 * 全局异常处理器，异常捕捉顺序从具体到抽象
 * 注解为 @ControllerAdvice 时方法需加 @ResponseBody 注解
 */
@RestControllerAdvice
public class ControllerExceptionHandler {

    protected static final Logger logger = LoggerFactory.getLogger(ControllerExceptionHandler.class);

    private final ApplicationConfig applicationConfig;

    public ControllerExceptionHandler(ApplicationConfig applicationConfig) {
        this.applicationConfig = applicationConfig;
    }

    /**
     * NotLoginException 异常处理器
     */
    @ExceptionHandler(NotLoginException.class)
    public Result notLoginExceptionHandler(NotLoginException ex) {
        return Result.error(ResultCodeConstants.ERROR_NOT_LOGIN, "未登录");
    }

    /**
     * NoPermissionException 异常处理器
     */
    @ExceptionHandler(NoPermissionException.class)
    public Result noPermissionExceptionHandler(NoPermissionException ex) {
        return Result.error(ResultCodeConstants.ERROR_DEFAULT, "无权限");
    }

    /**
     * LockException 异常处理器
     */
    @ExceptionHandler(LockException.class)
    public Result lockExceptionHandler(LockException ex) {
        logger.error("捕捉到 LockException 异常: ", ex);
        return Result.error(ResultCodeConstants.ERROR_DEFAULT, "系统繁忙，请稍后再试");
    }

    /**
     * AdapterException 异常处理器
     */
    @ExceptionHandler(AdapterException.class)
    public Result adapterExceptionHandler(AdapterException ex) {
        return Result.error(ResultCodeConstants.ERROR_DEFAULT, ex.getMessage());
    }

    /**
     * ApplicationException 异常处理器
     */
    @ExceptionHandler(ApplicationException.class)
    public Result applicationExceptionHandler(ApplicationException ex) {
        return Result.error(ResultCodeConstants.ERROR_DEFAULT, ex.getMessage());
    }

    /**
     * DomainException 异常处理器
     */
    @ExceptionHandler(DomainException.class)
    public Result domainExceptionHandler(DomainException ex) {
        return Result.error(ResultCodeConstants.ERROR_DEFAULT, ex.getMessage());
    }

    /**
     * UtilityException 异常处理器
     */
    @ExceptionHandler(UtilityException.class)
    public Result utilityExceptionHandler(UtilityException ex) {
        return Result.error(ResultCodeConstants.ERROR_DEFAULT, ex.getMessage());
    }

    // /**
    //  * NoResourceFoundException 异常处理器
    //  */
    // @ExceptionHandler(NoResourceFoundException.class)
    // public void noResourceFoundExceptionHandler(NoResourceFoundException ex) {
    //     return ResponseEntity.status(HttpStatus.NOT_FOUND).build();
    // }

    /**
     * 兜底异常处理器，统一返回 200
     */
    @ExceptionHandler(Exception.class)
    // @ResponseStatus(HttpStatus.INTERNAL_SERVER_ERROR)
    public Result unexpectedExceptionHandler(Exception ex) {

        String message = ex.getMessage();        // 仅异常信息
        // String message = ex.toString();       // 异常类名: 异常信息

        // 从堆栈中获取异常信息
        // if (message == null) {
        //    StringWriter errors = new StringWriter();
        //    e.printStackTrace(new PrintWriter(errors));
        //    message = errors.toString();
        // }

        // 未预期异常记录日志
        logger.error("捕捉到未预期异常", ex);

        if (applicationConfig.isDevMode()) {
            // 开发模式显示具体信息
            return Result.error(ResultCodeConstants.ERROR_DEFAULT, message);
        } else {
            // 非开发模式显示统一错误信息
            return Result.error(ResultCodeConstants.ERROR_DEFAULT, "系统发生错误");
        }
    }
}
