package com.example.backend.adapter.driven;

import com.example.backend.adapter.AdapterException;

/**
 * Persistence Exception
 */
public class PersistenceException extends AdapterException {

    public PersistenceException() {
        super();
    }

    public PersistenceException(String message) {
        super(message);
    }

    public PersistenceException(String message, Throwable cause) {
        super(message, cause);
    }

    public PersistenceException(Throwable cause) { super(cause); }
}