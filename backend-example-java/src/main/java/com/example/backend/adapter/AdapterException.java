package com.example.backend.adapter;

/**
 * Adapter Exception
 */
public class AdapterException extends RuntimeException {

    public AdapterException() { super(); }

    public AdapterException(String message) { super(message); }

    public AdapterException(String message, Throwable cause) { super(message, cause); }

    public AdapterException(Throwable cause) { super(cause); }
}
