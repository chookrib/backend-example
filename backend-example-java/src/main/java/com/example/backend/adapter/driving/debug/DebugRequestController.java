package com.example.backend.adapter.driving.debug;

import com.example.backend.adapter.driving.Result;
import com.fasterxml.jackson.databind.JsonNode;
import jakarta.servlet.http.HttpServletRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.web.bind.annotation.*;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Map;

/**
 * 调试请求 Controller
 */
@RestController
public class DebugRequestController {

    private static final Logger logger = LoggerFactory.getLogger(DebugRequestController.class);

    @PostMapping("/api/debug/request/complete")
    public Result complete(HttpServletRequest request, @RequestBody String requestBody) {
        return Result.okData(Map.of(
                "requestHeaders", new ArrayList<>(Collections.list(request.getHeaderNames())),
                "requestBody", requestBody
        ));
    }

    @PostMapping("/api/debug/request/body-string-required")
    public Result stringRequired(@RequestBody String requestBody) {
        return Result.okData(requestBody);
    }

    @PostMapping("/api/debug/request/body-string")
    public Result string(@RequestBody(required = false) String requestBody) {
        return Result.okData(requestBody);
    }

    @PostMapping("/api/debug/request/body-jsonnode-required")
    public Result jsonNodeRequired(@RequestBody JsonNode requestBody) {
        return Result.okData(requestBody);
    }

    @PostMapping("/api/debug/request/body-jsonnode")
    public Result jsonNode(@RequestBody(required = false) JsonNode requestBody) {
        return Result.okData(requestBody);
    }

    @PostMapping("/api/debug/request/body-object-required")
    public Result objectRequired(@RequestBody Object requestBody) {
        return Result.okData(requestBody);
    }

    @PostMapping("/api/debug/request/body-object")
    public Result object(@RequestBody(required = false) Object requestBody) {
        return Result.okData(requestBody);
    }

    // =================================================================================================================

    @GetMapping("/api/debug/request/param-required")
    public Result paramRequired(@RequestParam(name = "value") String value) {
        return Result.okData(value);
    }

    @GetMapping("/api/debug/request/param-required-with-default")
    public Result paramRequiredWithDefault(@RequestParam(name = "value", defaultValue = "default") String value) {
        return Result.okData(value);
    }

    @GetMapping("/api/debug/request/param")
    public Result param(@RequestParam(name = "value", required = false) String value) {
        return Result.okData(value);
    }

    @GetMapping("/api/debug/request/param-with-default")
    public Result paramWithDefault(@RequestParam(name = "value", required = false) String value) {
        return Result.okData(value);
    }

    // =================================================================================================================

    @GetMapping("/api/debug/request/path/{path}")
    public Result path(@PathVariable String path) {
        return Result.okData(path);
    }

}
