package com.example.backend.adapter.driving;

import com.example.backend.Application;
import com.example.backend.ApplicationMetadata;
import com.example.backend.utility.ValueUtility;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ResponseBody;

import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;
import java.util.Properties;

/**
 * Well Known Controller
 */
@Controller
public class WellKnownController {

    private static final Logger logger = LoggerFactory.getLogger(WellKnownController.class);

    private static final LocalDateTime startTime = LocalDateTime.now();

    private final ApplicationMetadata applicationMetadata;

    public WellKnownController(ApplicationMetadata applicationMetadata){
        this.applicationMetadata = applicationMetadata;
    }

    /**
     * 应用信息，显示非涉密信息
     */
    @GetMapping(value = "/.well-known/metadata", produces = "text/plain;charset=UTF-8")
    @ResponseBody
    public String metadata() {
        Properties props = applicationMetadata.getManifestProperties();
        return "File-Name: " + applicationMetadata.getFileName() +
                System.lineSeparator() +
                "Build-Time: " + props.getProperty("Build-Time", "") +
                System.lineSeparator() +
                "Git-Commit-Id-Abbrev: " + props.getProperty("Git-Commit-Id-Abbrev", "") +
                System.lineSeparator() +
                "Start-Time: " + ValueUtility.formatDateTime(startTime) +
                System.lineSeparator();
    }

    /**
     * 应用信息，显示非涉密信息，JSON格式
     */
    @GetMapping("/.well-known/metadata.json")
    @ResponseBody
    public Map<String, ?> metadataJson() {
        Properties props = applicationMetadata.getManifestProperties();
        Map<String, Object> response = new HashMap<>();
        response.put("fileName", applicationMetadata.getFileName());
        response.put("buildTime", props.getProperty("Build-Time", ""));
        response.put("gitCommitIdAbbrev", props.getProperty("Git-Commit-Id-Abbrev", ""));
        response.put("startTime", ValueUtility.formatDateTime(startTime));
        return response;
    }
}


