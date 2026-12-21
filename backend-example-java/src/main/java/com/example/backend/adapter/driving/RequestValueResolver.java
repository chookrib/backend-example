package com.example.backend.adapter.driving;

import com.example.backend.utility.JsonExtractor;
import com.example.backend.utility.ValueUtility;
import com.fasterxml.jackson.databind.JsonNode;

import java.util.LinkedHashMap;
import java.util.List;

/**
 * 请求 Value Resolver
 */
public final class RequestValueResolver {

    /**
     * 构造 JSON Extractor
     */
    public static JsonExtractor buildJsonExtractor(String requestBody) {
        try {
            return new JsonExtractor(requestBody);
        } catch (Exception ex) {
            throw new ControllerException("请求体不是合法的 JSON");
        }
    }

    // =================================================================================================================

    public static final int DEFAULT_PAGE_NUM = 1;
    public static final int DEFAULT_PAGE_SIZE = 10;

    /**
     * 规范化页码
     */
    public static int normalizePageNum(String pageNum) {
        int pn = ValueUtility.defaultIfNull(
                ValueUtility.toIntAllowBlankOrThrow(pageNum, "页码无效"),
                DEFAULT_PAGE_NUM
        );
        return pn >= 1 ? pn : DEFAULT_PAGE_NUM;
    }

    /**
     * 规范化页大小
     */
    public static int normalizePageSize(String pageSize) {
        int ps = ValueUtility.defaultIfNull(
                ValueUtility.toIntAllowBlankOrThrow(pageSize, "页大小无效"),
                DEFAULT_PAGE_SIZE
        );
        return ps >= 1 && ps <= 100 ? ps : DEFAULT_PAGE_SIZE;
    }

    /**
     * 分页参数
     */
    public record Pagination(int pageNum, int pageSize, int totalCount) { }

    /**
     * 验证并修正分页参数
     */
    public static Pagination normalizePagination(int pageNum, int pageSize, int totalCount) {
        if (pageSize < 1) {
            pageSize = 1;
        }
        if (totalCount < 0) {
            totalCount = 0;
        }
        int maxPageNum = (totalCount + pageSize - 1) / pageSize;    // 向上取整
        if (maxPageNum < 1) {
            maxPageNum = 1;
        }
        if (pageNum < 1) {
            pageNum = 1;
        } else if (pageNum > maxPageNum) {
            pageNum = maxPageNum;
        }
        return new Pagination(pageNum, pageSize, totalCount);
    }

    // =================================================================================================================

    private static final List<String> ORDER_ASC = List.of("asc", "ascending");
    private static final List<String> ORDER_DESC = List.of("desc", "descending");

    /**
     * 取排序参数，返回值为有序 Map
     */
    public static LinkedHashMap<String, Boolean> getSortOptions(JsonNode jsonNode) {
        LinkedHashMap<String, Boolean> map = new LinkedHashMap<>();
        if (jsonNode == null || jsonNode.isMissingNode() || !jsonNode.isArray()) {
            return map;
        }
        for (JsonNode n : jsonNode) {
            String field = n.path("field").asText();
            String order = n.path("order").asText();

            if (ValueUtility.isBlank(field)) {
                continue;   // 忽略空排序项
                // throw new ControllerException("排序字段不能为空");
            }
            if (ORDER_ASC.contains(order.toLowerCase())) {
                map.put(field, true);
            } else if (ORDER_DESC.contains(order.toLowerCase())) {
                map.put(field, false);
            } else {
                continue;   // 忽略无效方向值，退回默认排序
                // throw new ControllerException("排序方向值无效");
            }
        }
        return map;
    }
}
