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

    @RequestMapping(value = "/api/debug/request/complete", method = RequestMethod.POST)
    public Result complete(HttpServletRequest request, @RequestBody String requestBody) {
        return Result.okData(Map.of(
                "requestHeaders", new ArrayList<>(Collections.list(request.getHeaderNames())),
                 "requestBody", requestBody
        ));
    }

    @RequestMapping(value = "/api/debug/request/string-required", method = RequestMethod.POST)
    public Result stringRequired(@RequestBody String requestBody) {
        return Result.okData(requestBody);
    }

    @RequestMapping(value = "/api/debug/request/string", method = RequestMethod.POST)
    public Result string(@RequestBody(required = false) String requestBody) {
        return Result.okData(requestBody);
    }

    @RequestMapping(value = "/api/debug/request/jsonnode-required", method = RequestMethod.POST)
    public Result jsonNodeRequired(@RequestBody JsonNode requestBody) {
        return Result.okData(requestBody);
    }

    @RequestMapping(value = "/api/debug/request/jsonnode", method = RequestMethod.POST)
    public Result jsonNode(@RequestBody(required = false) JsonNode requestBody) {
        return Result.okData(requestBody);
    }

    @RequestMapping(value = "/api/debug/request/object-required", method = RequestMethod.POST)
    public Result objectRequired(@RequestBody Object requestBody) {
        return Result.okData(requestBody);
    }

    @RequestMapping(value = "/api/debug/request/object", method = RequestMethod.POST)
    public Result object(@RequestBody(required = false) Object requestBody) {
        return Result.okData(requestBody);
    }

    // =================================================================================================================

    @RequestMapping(value = "/api/debug/request/param", method = RequestMethod.GET)
    public Result param(@RequestParam(required = false, name = "value", defaultValue = "0") String value) {
        return Result.okData(value);
    }

    @RequestMapping(value = "/api/debug/request/path/{path}", method = RequestMethod.GET)
    public Result path(@PathVariable String path) {
        return Result.okData(path);
    }

}
