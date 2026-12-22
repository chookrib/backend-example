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
     * 销毁释放资源，根据具体实现
     */
    void destroy();
}
