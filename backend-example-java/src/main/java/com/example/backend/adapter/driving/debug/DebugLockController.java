package com.example.backend.adapter.driving.debug;

import com.example.backend.adapter.driving.Result;
import com.example.backend.application.sys.lock.LockException;
import com.example.backend.application.debug.LockDebugService;
import com.example.backend.utility.ValueUtility;
import jakarta.servlet.http.HttpServletRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

/**
 * 调试锁 Controller
 */
@RestController
public class DebugLockController {

    private static final Logger logger = LoggerFactory.getLogger(DebugLockController.class);

    private final LockDebugService lockDebugService;

    public DebugLockController(LockDebugService lockDebugService) {
        this.lockDebugService = lockDebugService;
    }

    /**
     * 设置 count
     */
    @RequestMapping(value = "/api/debug/lock/set-count", method = RequestMethod.GET)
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
    @RequestMapping(value = "/api/debug/lock/decrease-count", method = RequestMethod.GET)
    public Result decreaseCount() {
        lockDebugService.decreaseCount();
        return Result.ok();
    }

    /**
     * 减少 count，加锁
     */
    @RequestMapping(value = "/api/debug/lock/decrease-count-with-lock", method = RequestMethod.GET)
    public Result decreaseCountWithLock() {
        lockDebugService.decreaseCountWithLock();
        return Result.ok();
    }

    // =================================================================================================================

    /**
     * Thread.Sleep
     */
    @RequestMapping(value = "/api/debug/lock/thread-sleep", method = RequestMethod.GET)
    public Result threadSleep() {
        lockDebugService.threadSleep();
        return Result.ok();
    }

    // =================================================================================================================

    /**
     * 抛出 LockException 异常
     */
    @RequestMapping(value = "/api/debug/lock/exception", method = RequestMethod.GET)
    public Result exception() {
        throw new LockException("抛出 LockException 异常");
    }
}


