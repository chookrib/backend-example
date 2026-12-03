package com.example.backend.application.sys.lock;

import com.example.backend.application.ApplicationException;

/**
 * Lock Exception
 */
public class LockException extends ApplicationException {

    public LockException() {
        super();
    }

    public LockException(String message) {
        super(message);
    }

    public LockException(String message, Throwable cause) {
        super(message, cause);
    }

    public LockException(Throwable cause) {
        super(cause);
    }
}
