package com.example.backend.application.sys.lock;

import com.example.backend.application.ApplicationException;
import org.redisson.api.RLock;
import org.redisson.api.RedissonClient;
import org.redisson.config.Config;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.util.concurrent.TimeUnit;

/**
 * 基于 Redisson 实现的锁 Service
 */
public class RedissonLockService implements LockService {

    private static final Logger logger = LoggerFactory.getLogger(RedissonLockService.class);

    private final String appNameEscape;
    private final boolean isDevMode;
    private final RedissonClient redissonClient;

    // public RedissonLockService(RedissonClient redissonClient) {
    public RedissonLockService(
            String appName, boolean isDevMode, String address, String password, int database
    ) {
        // this.redissonClient = redissonClient;
        this.appNameEscape = appName.replace(":", "-");
        this.isDevMode = isDevMode;
        try {
            Config config = new Config();
            config.setPassword(password.equalsIgnoreCase("") ? null : password)    // 空密码需转为 null
                    .useSingleServer()
                    .setAddress(address)
                    .setDatabase(database);
            this.redissonClient = org.redisson.Redisson.create(config);
        } catch (Exception ex) {
            throw new ApplicationException("RedissonLockService 初始化失败", ex);
        }
    }

    @Override
    public LockHandle lock(String key) {
        String lockKey = appNameEscape + ":lock:" + key;
        RLock lock = redissonClient.getLock(lockKey);
        try {
            if (lock.tryLock(10, TimeUnit.SECONDS)) {
                if (isDevMode) {
                    logger.info("线程 {} 获取 Redisson 锁 {} 成功", Thread.currentThread().getName(), key);
                }
                return new RedissonLockHandle(isDevMode, lock, key);
            } else {
                throw new LockException("获取 Redisson 锁 %s 失败".formatted(key));
            }
        } catch (InterruptedException ex) {
            throw new LockException("获取 Redisson 锁 %s 失败: %s".formatted(key, ex.getMessage()), ex);
        }
    }

    @Override
    public void destroy() {
        if (redissonClient != null && !redissonClient.isShutdown()) {
            redissonClient.shutdown();
            if (isDevMode) {
                logger.info("锁服务关闭 RedissonClient");
            }
        }
    }

    /**
     * RedissonLock 锁处理器
     */
    private static class RedissonLockHandle implements LockHandle {

        private final boolean isDevMode;
        private final RLock lock;
        private final String lockKey;

        public RedissonLockHandle(boolean isDevMode, RLock lock, String lockKey) {
            this.isDevMode = isDevMode;
            this.lock = lock;
            this.lockKey = lockKey;
        }

        @Override
        public void close() {
            if (lock.isLocked() && lock.isHeldByCurrentThread()) {
                lock.unlock();
                if (isDevMode) {
                    logger.info("线程 {} 释放 Redisson 锁 {} 成功", Thread.currentThread().getName(), lockKey);
                }
            }
        }
    }
}