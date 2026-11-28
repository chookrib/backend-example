package com.example.backend.application.test;

import com.example.backend.application.ApplicationException;
import com.example.backend.application.sys.lock.LockHandle;
import com.example.backend.application.sys.lock.LockKeyConstants;
import com.example.backend.application.sys.lock.LockService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Component;

/**
 * 测试锁 Service
 */
@Component
public class TestLockService {

    private static final Logger logger = LoggerFactory.getLogger(TestLockService.class);

    private final LockService lockService;

    public TestLockService(LockService lockService) {
        this.lockService = lockService;
    }

    private int count = 0;

    /**
     * 设置 count
     */
    public void setCount(int value) {
        count = value;
        logger.info("设置 count = {}", value);
    }

    /**
     * 减少 count，不加锁
     */
    public boolean decreaseCount() {
        int c = count;
        if (c > 0) {
            count--;
            logger.info("减少 count 成功: {} - 1 = {}", c, count);
            return true;
        } else {
            logger.info("减少 count 失败: {}", c);
            return false;
        }
    }

    /**
     * 减少 count，加锁
     */
    public void decreaseCountWithLock() {
        try (LockHandle lock = lockService.lock(LockKeyConstants.TEST)) {
            decreaseCount();
        }
    }

    // =================================================================================================================

    /**
     * Thread.Sleep
     */
    public void threadSleep() {
        try {
            Thread.sleep(10 * 1000);
        } catch (InterruptedException ex) {
            throw new ApplicationException(ex);
        }
    }
}
