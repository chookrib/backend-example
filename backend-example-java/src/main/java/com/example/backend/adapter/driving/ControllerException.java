package com.example.backend.adapter.driving;

import com.example.backend.adapter.AdapterException;

/**
 * Controller Exception
 */
public class ControllerException extends AdapterException {

    public ControllerException() { super(); }

    public ControllerException(String message) {
        super(message);
    }

    public ControllerException(String message, Throwable cause) { super(message, cause); }

    public ControllerException(Throwable cause) { super(cause); }
}