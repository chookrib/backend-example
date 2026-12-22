package com.example.backend.application.sys.lock;

/**
 * 锁 Service 接口
 */
public interface LockService {

    /**
     * 获取一个锁，返回锁句柄，使用 try-with-resources 语法自动释放锁
     */
    LockHandle lock(String key);

    /**
     * 销毁锁服务，释放实现所持有的外部资源（如 Redis 连接），无外部资源时为空操作
     */
    void destroy();
}
