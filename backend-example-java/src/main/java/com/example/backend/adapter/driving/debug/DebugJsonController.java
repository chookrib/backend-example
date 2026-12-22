package com.example.backend.adapter.driving.debug;

import com.example.backend.adapter.driving.Result;
import com.example.backend.utility.JsonExtractor;
import com.example.backend.utility.JsonUtility;
import com.example.backend.utility.ValueUtility;
import com.fasterxml.jackson.databind.node.MissingNode;
import com.fasterxml.jackson.databind.node.NullNode;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

/**
 * 调试 JSON Controller
 */
@RestController
public class DebugJsonController {

    private static final Logger logger = LoggerFactory.getLogger(DebugJsonController.class);

    @RequestMapping(value = "/api/debug/json/serialize", method = RequestMethod.GET)
    public Result serialize() {
        return Result.okData(
                ValueUtility.LinkedHashMapBuilder.of()
                        .put("serializeNull", JsonUtility.serialize(null))
                        .put("serializeBlank", JsonUtility.serialize(""))
                        .put("serializeStringEnglish", JsonUtility.serialize("English"))
                        .put("serializeStringChinese", JsonUtility.serialize("中文"))
                        .build()
        );
    }

    @RequestMapping(value = "/api/debug/json/deserialize", method = RequestMethod.GET)
    public Result deserialize() {
        return Result.okData(
                ValueUtility.LinkedHashMapBuilder.of()
                        // .put("deserializeNull", JsonUtility.deserialize(null))  // argument "content" is null
                        .put("deserializeBlank", JsonUtility.deserialize(""))   // MissingNode
                        .put("deserializeBlankClass", JsonUtility.deserialize("").getClass())   // com.fasterxml.jackson.databind.node.MissingNode
                        .build()
        );
    }

    @RequestMapping(value = "/api/debug/json/as-text", method = RequestMethod.GET)
    public Result tasText() {
        return Result.okData(
                ValueUtility.LinkedHashMapBuilder.<String, Object>of()
                        .put("missingNodeAsText", MissingNode.getInstance().asText())   // ""
                        .put("nullNodeAsText", NullNode.getInstance().asText())         // "null"
                        .build()
        );
    }

    @RequestMapping(value = "/api/debug/json/extractor", method = RequestMethod.GET)
    public Result extractor() {
        String jsonString = """
                {
                    "1": {
                        "1_1": "1-1",
                        "1_2": "1-2"
                    },
                    "2":{
                        "2_1": 21,
                        "2_2": 22
                    },
                    "3": ["31", 32]
                }
                """;
        JsonExtractor jsonExtractor = new JsonExtractor(jsonString);

        return Result.okData(
                ValueUtility.LinkedHashMapBuilder.<String, Object>of()
                        .put("1", jsonExtractor.getStringOrEmpty("1"))
                        .put("2", jsonExtractor.getStringOrEmpty(List.of("1", "1_1")))
                        .put("3", jsonExtractor.getStringOrEmpty(List.of("1", "1_1", "1_1_1")))
                        .put("4", jsonExtractor.getStringOrEmpty(List.of("2", "2_1")))
                        .put("5", jsonExtractor.getStringList("3"))
                        .build()
        );
    }

}
