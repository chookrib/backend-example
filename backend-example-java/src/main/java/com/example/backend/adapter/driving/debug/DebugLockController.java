package com.example.backend.adapter.driving.debug;

import com.example.backend.adapter.driving.Result;
import com.example.backend.application.debug.LockDebugService;
import com.example.backend.utility.ValueUtility;
import jakarta.servlet.http.HttpServletRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.context.annotation.Conditional;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

/**
 * 调试锁 Controller
 */
@RestController
@Conditional(DebugCondition.class)
public class DebugLockController {

    private static final Logger logger = LoggerFactory.getLogger(DebugLockController.class);

    private final LockDebugService lockDebugService;

    public DebugLockController(LockDebugService lockDebugService) {
        this.lockDebugService = lockDebugService;
    }

    /**
     * 设置 count
     */
    @GetMapping("/debug/lock/set-count")
    public Result setCount(HttpServletRequest request) {
        int value = ValueUtility.defaultIfNull(
                ValueUtility.toIntOrNull(request.getParameter("value")),
                1);
        lockDebugService.setCount(value);
        return Result.okData(Map.of("count", value));
    }

    /**
     * 减少 count，不加锁
     */
    @GetMapping("/debug/lock/decrease-count")
    public Result decreaseCount() {
        lockDebugService.decreaseCount();
        return Result.ok();
    }

    /**
     * 减少 count，加锁
     */
    @GetMapping("/debug/lock/decrease-count-with-lock")
    public Result decreaseCountWithLock() {
        lockDebugService.decreaseCountWithLock();
        return Result.ok();
    }

    // =================================================================================================================

    /**
     * Thread.Sleep
     */
    @GetMapping("/debug/lock/thread-sleep")
    public Result threadSleep() {
        lockDebugService.threadSleep();
        return Result.ok();
    }

}


