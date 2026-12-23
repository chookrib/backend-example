package com.example.backend.adapter.driving.debug;

import com.example.backend.adapter.driving.Result;
import com.example.backend.utility.IdentifierUtility;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.ArrayList;
import java.util.List;

/**
 * 调试标识生器 Controller
 */
@RestController
public class DebugIdentifierController {

    private static final Logger logger = LoggerFactory.getLogger(DebugIdentifierController.class);

    @GetMapping("/api/debug/identifier/uuidv4")
    public Result uuidv4() {
        List<String> list = new ArrayList<>();
        for (int i = 0; i < 10; i++) {
            list.add(IdentifierUtility.generateUUIDv4());
        }
        return Result.okData(list);
    }

    @GetMapping("/api/debug/identifier/uuidv7")
    public Result uuidv7() {
        List<String> list = new ArrayList<>();
        for (int i = 0; i < 10; i++) {
            list.add(IdentifierUtility.generateUUIDv7());
        }
        return Result.okData(list);
    }
}
