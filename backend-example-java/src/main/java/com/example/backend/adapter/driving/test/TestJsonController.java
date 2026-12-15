package com.example.backend.adapter.driving.test;

import com.example.backend.adapter.driving.Result;
import com.example.backend.utility.JsonExtractor;
import com.example.backend.utility.JsonUtility;
import com.example.backend.utility.ValueUtility;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.node.MissingNode;
import com.fasterxml.jackson.databind.node.NullNode;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

/**
 * JSON 测试 Controller
 */
@RestController
public class TestJsonController {

    private static final Logger logger = LoggerFactory.getLogger(TestJsonController.class);

    @RequestMapping(value = "/api/test/json/serialize", method = RequestMethod.GET)
    public Result testJsonSerialize() {
        return Result.okData(
                ValueUtility.LinkedHashMapBuilder.of()
                        .put("serializeNull", JsonUtility.serialize(null))
                        .put("serializeBlank", JsonUtility.serialize(""))
                        .put("serializeStrEn", JsonUtility.serialize("Test"))
                        .put("serializeStrCn", JsonUtility.serialize("测试"))
                        .build()
        );
    }

    @RequestMapping(value = "/api/test/json/deserialize", method = RequestMethod.GET)
    public Result testJsonDeserialize() {
        return Result.okData(
                ValueUtility.LinkedHashMapBuilder.of()
                        // .put("deserializeNull", JsonUtility.deserialize(null))  // argument "content" is null
                        .put("deserializeBlank", JsonUtility.deserialize(""))
                        .put("deserializeBlankClass", JsonUtility.deserialize("").getClass())   // com.fasterxml.jackson.databind.node.MissingNode
                        .build()
        );
    }

    @RequestMapping(value = "/api/test/json/as-text", method = RequestMethod.GET)
    public Result testJsonAsText() {
        return Result.okData(
                ValueUtility.LinkedHashMapBuilder.<String, Object>of()
                        .put("missingNodeAsText", MissingNode.getInstance().asText())   // ""
                        .put("nullNodeAsText", NullNode.getInstance().asText())         // "null"
                        .build()
        );
    }

    @RequestMapping(value = "/api/test/json/extractor", method = RequestMethod.GET)
    public Result testJsonExtractor() {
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
                        .put("test1", jsonExtractor.getStringOrEmpty("1"))
                        .put("test2", jsonExtractor.getStringOrEmpty(List.of("1", "1_1")))
                        .put("test3", jsonExtractor.getStringOrEmpty(List.of("1", "1_1", "1_1_1")))
                        .put("test4", jsonExtractor.getStringOrEmpty(List.of("2", "2_1")))
                        .put("test5", jsonExtractor.getStringList("3"))
                        .build()
                // Map.of(
                //         "test1", jsonExtractor.getString("1"),
                //         "test2", jsonExtractor.getString("1.1_1"),
                //         "test3", jsonExtractor.getStringOrEmpty("1.1_1.1_1_1"),
                //         "test4", jsonExtractor.getString("2.2_1")
                //         )
        );
    }

}
