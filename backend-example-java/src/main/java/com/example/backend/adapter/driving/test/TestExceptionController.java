package com.example.backend.adapter.driving.test;

import com.example.backend.adapter.driving.Result;
import com.example.backend.utility.UtilityException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.web.bind.annotation.RestController;

/**
 * 测试异常 Controller
 */
@RestController
public class TestExceptionController {

    private static final Logger logger = LoggerFactory.getLogger(TestExceptionController.class);

    /**
     * 测试异常，自定义异常
     */
    @RequestMapping(value = "/api/test/exception/custom", method = RequestMethod.GET)
    public Result custom() {
        throw new UtilityException();
    }

    /**
     * 测试异常，非自定义异常
     */
    @RequestMapping(value = "/api/test/exception/non-custom", method = RequestMethod.GET)
    public Result exception() {
        throw new RuntimeException("测试异常");
    }
}


