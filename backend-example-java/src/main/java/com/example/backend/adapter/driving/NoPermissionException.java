package com.example.backend.adapter.driving;

/**
 * 无权限 Exception
 */
public class NoPermissionException extends ControllerException {

    public NoPermissionException() { super(); }

    public NoPermissionException(String message) { super(message); }

    public NoPermissionException(String message, Throwable cause) { super(message, cause); }

    public NoPermissionException(Throwable cause) { super(cause); }
}

