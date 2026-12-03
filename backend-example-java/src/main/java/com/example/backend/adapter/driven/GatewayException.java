package com.example.backend.adapter.driven;

import com.example.backend.adapter.AdapterException;

/**
 * Gateway Exception
 */
public class GatewayException extends AdapterException {

    public GatewayException() {
        super();
    }

    public GatewayException(String message) { super(message); }

    public GatewayException(String message, Throwable cause) {
        super(message, cause);
    }

    public GatewayException(Throwable cause) {
        super(cause);
    }
}