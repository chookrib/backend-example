package com.example.backend.adapter.driven;

import com.example.backend.adapter.AdapterException;

/**
 * Client Exception
 */
public class ClientException extends AdapterException {

    public ClientException() {
        super();
    }

    public ClientException(String message) { super(message); }

    public ClientException(String message, Throwable cause) {
        super(message, cause);
    }

    public ClientException(Throwable cause) {
        super(cause);
    }
}