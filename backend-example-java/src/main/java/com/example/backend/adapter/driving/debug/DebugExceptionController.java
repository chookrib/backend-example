package com.example.backend.adapter.driving.debug;

import com.example.backend.adapter.driving.ControllerException;
import com.example.backend.adapter.driving.Result;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.web.bind.annotation.RestController;

/**
 * 调试异常 Controller
 */
@RestController
public class DebugExceptionController {

    private static final Logger logger = LoggerFactory.getLogger(DebugExceptionController.class);

    /**
     * 抛出自定义异常
     */
    @RequestMapping(value = "/api/debug/exception/custom", method = RequestMethod.GET)
    public Result custom() {
        throw new ControllerException("抛出 ControllerException 异常");
    }

    /**
     * 抛出非自定义异常
     */
    @RequestMapping(value = "/api/degub/exception/non-custom", method = RequestMethod.GET)
    public Result exception() {
        throw new RuntimeException("抛出 Exception 异常");
    }
}


