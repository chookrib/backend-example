package com.example.backend.application.sys.lock;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.locks.ReentrantLock;

/**
 * 基于 ReentrantLock 实现的锁 Service
 */
public class ReentrantLockService implements LockService {

    private static final Logger logger = LoggerFactory.getLogger(ReentrantLockService.class);

    private final boolean isDevMode;

    // 存储锁对象的Map，Key为锁标识，Value为ReentrantLock实例
    private final ConcurrentHashMap<String, ReentrantLock> lockMap = new ConcurrentHashMap<>();

    public ReentrantLockService(boolean isDevMode){
        this.isDevMode = isDevMode;
    }

    @Override
    public LockHandle lock(String key) {
        ReentrantLock lock = lockMap.computeIfAbsent(key, k -> new ReentrantLock());
        try {
            if (lock.tryLock(10, TimeUnit.SECONDS)) {
                if (isDevMode) {
                    logger.info("线程 {} 获取 ReentrantLock 锁 {} 成功", Thread.currentThread().getName(), key);
                }
                return new ReentrantLockHandle(isDevMode, lock, key);
            } else {
                throw new LockException("获取 Reentrant 锁 %s 失败".formatted(key));
            }
        } catch (InterruptedException ex) {
            throw new LockException("获取 Reentrant 锁 %s 失败: %s".formatted(key, ex.getMessage()), ex);
        }
    }

    /**
     * ReentrantLock 锁处理器
     */
    private static class ReentrantLockHandle implements LockHandle {

        private final boolean isDevMode;
        private final ReentrantLock reentrantLock;
        private final String key;

        public ReentrantLockHandle(boolean isDevMode, ReentrantLock reentrantLock, String key) {
            this.isDevMode = isDevMode;
            this.reentrantLock = reentrantLock;
            this.key = key;
        }

        @Override
        public void close() {
            if(reentrantLock.isLocked() && reentrantLock.isHeldByCurrentThread()) {
                reentrantLock.unlock();
                if (isDevMode) {
                    logger.info("线程 {} 释放 Reentrant 锁 {} 成功", Thread.currentThread().getName(), key);
                }
            }
        }
    }

    @Override
    public void destroy() {

    }
}