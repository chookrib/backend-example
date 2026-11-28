package com.example.backend.application.sys.lock;

/**
 * 锁句柄，使用 try-with-resources 语法自动释放锁
 */
public interface LockHandle extends AutoCloseable {

    @Override
    void close();
}
