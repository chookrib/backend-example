package com.example.backend.adapter.driving;

/**
 * 未登录 Exception
 */
public class NotLoginException extends ControllerException {

    public NotLoginException() { super(); }

    public NotLoginException(String message) { super(message); }

    public NotLoginException(String message, Throwable cause) { super(message, cause); }

    public NotLoginException(Throwable cause) { super(cause); }
}

