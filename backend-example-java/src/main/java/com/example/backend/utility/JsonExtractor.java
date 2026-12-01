package com.example.backend.utility;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.node.MissingNode;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.List;

/**
 * JSON Extractor
 */
public class JsonExtractor {

    private final JsonNode rootNode;

    public JsonExtractor(String jsonString) {
        this.rootNode = JsonUtility.deserialize(jsonString);
    }

    /**
     * 获取节点，失败返回 MissingNode
     */
    public JsonNode getNode(String name) {
        if (ValueUtility.isBlank(name)) {
            return MissingNode.getInstance();
        }
        return rootNode.path(name);
    }

    /**
     * 获取节点，失败抛出指定消息异常
     */
    public JsonNode getNodeOrThrow(String name, String message) {
        JsonNode node = getNode(name);
        if (node.isMissingNode()) {
            throw new UtilityException(ValueUtility.isBlank(message) ? "JSON 中 %s 不存在".formatted(name) : message);
        }
        return node;
    }

    /**
     * 获取节点，失败抛出异常
     */
    public JsonNode getNodeOrThrow(String name) {
        return getNodeOrThrow(name, "JSON 中 %s 不存在".formatted(name));
    }

    /**
     * 获取节点，失败返回 MissingNode
     */
    public JsonNode getNode(List<String> names) {
        if (names == null || names.isEmpty()) {
            return MissingNode.getInstance();
        }
        JsonNode node = rootNode;
        for (String name : names) {
            node = node.path(name);
            if (node.isMissingNode()) {
                return MissingNode.getInstance();
            }
        }
        return node;
    }

    /**
     * 获取节点，失败抛出指定消息异常
     */
    public JsonNode getNodeOrThrow(List<String> names, String message) {
        JsonNode node = getNode(names);
        if (node.isMissingNode()) {
            throw new UtilityException(
                    ValueUtility.isBlank(message) ?
                            "JSON 中 %s 不存在".formatted(String.join(".", names)) : message
            );
        }
        return node;
    }

    /**
     * 获取节点，失败抛出异常
     */
    public JsonNode getNodeOrThrow(List<String> names) {
        return getNodeOrThrow(names, "JSON 中 %s 不存在".formatted(String.join(".", names)));
    }

    // =================================================================================================================

    /**
     * 获取字符串值，失败返回 null
     */
    public String getStringOrNull(String name) {
        JsonNode node = getNode(name);
        if (node.isMissingNode() || node.isNull()) {
            return null;
        }
        if (node.isValueNode()) {
            return node.asText();
        }
        return node.toString();
    }

    /**
     * 获取字符串值，失败返回空字符串
     */
    public String getStringOrEmpty(String name) {
        return ValueUtility.emptyIfNull(getStringOrNull(name));
    }

    /**
     * 获取字符串值，如果为空字符串抛出指定消息异常
     */
    public String getNotBlankStringOrThrow(String name, String message) {
        String value = getStringOrEmpty(name);
        if (ValueUtility.isBlank(value)) {
            throw new UtilityException(ValueUtility.isBlank(message) ? "JSON 中 %s 为空字符串".formatted(name) : message);
        }
        return value;
    }

    /**
     * 获取字符串值，如果为空字符串抛出异常
     */
    public String getNotBlankStringOrThrow(String name) {
        return getNotBlankStringOrThrow(name, "JSON 中 %s 为空字符串".formatted(name));
    }

    /**
     * 获取字符串值，失败返回 null
     */
    public String getStringOrNull(List<String> names) {
        JsonNode node = getNode(names);
        if (node.isMissingNode() || node.isNull()) {
            return null;
        }
        if (node.isValueNode()) {
            return node.asText();
        }
        return node.toString();
    }

    /**
     * 获取字符串值，失败返回空字符串
     */
    public String getStringOrEmpty(List<String> names) {
        return ValueUtility.emptyIfNull(getStringOrNull(names));
    }

    /**
     * 获取字符串值，如果为空字符串抛出指定消息异常
     */
    public String getNotBlankStringOrThrow(List<String> names, String message) {
        String value = getStringOrEmpty(names);
        if (ValueUtility.isBlank(value)) {
            throw new UtilityException(
                    ValueUtility.isBlank(message) ?
                            "JSON 中 %s 为空字符串".formatted(String.join(".", names)) : message
            );
        }
        return value;
    }

    /**
     * 获取字符串值，如果为空字符串抛出异常
     */
    public String getNotBlankStringOrThrow(List<String> names) {
        return getNotBlankStringOrThrow(names, "JSON 中 %s 为空字符串".formatted(String.join(".", names)));
    }

    // =================================================================================================================

    /**
     * 获取字符串列表
     */
    public List<String> getStringList(String name) {
        JsonNode node = getNode(name);
        List<String> list = new ArrayList<>();
        if (node.isMissingNode() || !node.isArray()) {
            return list;
        }
        for (JsonNode n : node) {
            list.add(n.asText().trim());
        }
        return list;
    }

    /**
     * 获取字符串列表
     */
    public List<String> getStringList(List<String> names) {
        JsonNode node = getNode(names);
        List<String> list = new ArrayList<>();
        if (node.isMissingNode() || !node.isArray()) {
            return list;
        }
        for (JsonNode n : node) {
            list.add(n.asText().trim());
        }
        return list;
    }

    // =================================================================================================================

    public Boolean getBoolOrNull(String name) {
        return ValueUtility.toBoolOrNull(getStringOrEmpty(name));
    }

    public boolean getBoolOrThrow(String name, String message) {
        return ValueUtility.toBoolOrThrow(getStringOrEmpty(name), message);
    }

    public boolean getBoolOrThrow(String name) {
        return ValueUtility.toBoolOrThrow(getStringOrEmpty(name));
    }

    public Boolean getBoolAllowBlankOrThrow(String name, String message) {
        return ValueUtility.toBoolAllowBlankOrThrow(getStringOrEmpty(name), message);
    }

    public Boolean getBoolAllowBlankOrThrow(String name) {
        return ValueUtility.toBoolAllowBlankOrThrow(getStringOrEmpty(name));
    }

    public Boolean getBoolOrNull(List<String> names) {
        return ValueUtility.toBoolOrNull(getStringOrEmpty(names));
    }

    public boolean getBoolOrThrow(List<String> names, String message) {
        return ValueUtility.toBoolOrThrow(getStringOrEmpty(names), message);
    }

    public boolean getBoolOrThrow(List<String> names) {
        return ValueUtility.toBoolOrThrow(getStringOrEmpty(names));
    }

    public Boolean getBoolAllowBlankOrThrow(List<String> names, String message) {
        return ValueUtility.toBoolAllowBlankOrThrow(getStringOrEmpty(names), message);
    }

    public Boolean getBoolAllowBlankOrThrow(List<String> names) {
        return ValueUtility.toBoolAllowBlankOrThrow(getStringOrEmpty(names));
    }

    // =================================================================================================================

    public Integer getIntOrNull(String name) {
        return ValueUtility.toIntOrNull(getStringOrEmpty(name));
    }

    public int getIntOrThrow(String name, String message) {
        return ValueUtility.toIntOrThrow(getStringOrEmpty(name), message);
    }

    public int getIntOrThrow(String name) {
        return ValueUtility.toIntOrThrow(getStringOrEmpty(name));
    }

    public Integer getIntAllowBlankOrThrow(String name, String message) {
        return ValueUtility.toIntAllowBlankOrThrow(getStringOrEmpty(name), message);
    }

    public Integer getIntAllowBlankOrThrow(String name) {
        return ValueUtility.toIntAllowBlankOrThrow(getStringOrEmpty(name));
    }

    public Integer getIntOrNull(List<String> names) {
        return ValueUtility.toIntOrNull(getStringOrEmpty(names));
    }

    public int getIntOrThrow(List<String> names, String message) {
        return ValueUtility.toIntOrThrow(getStringOrEmpty(names), message);
    }

    public int getIntOrThrow(List<String> names) {
        return ValueUtility.toIntOrThrow(getStringOrEmpty(names));
    }

    public Integer getIntAllowBlankOrThrow(List<String> names, String message) {
        return ValueUtility.toIntAllowBlankOrThrow(getStringOrEmpty(names), message);
    }

    public Integer getIntAllowBlankOrThrow(List<String> names) {
        return ValueUtility.toIntAllowBlankOrThrow(getStringOrEmpty(names));
    }

    // =================================================================================================================

    public Long getLongOrNull(String name) {
        return ValueUtility.toLongOrNull(getStringOrEmpty(name));
    }

    public long getLongOrThrow(String name, String message) {
        return ValueUtility.toLongOrThrow(getStringOrEmpty(name), message);
    }

    public long getLongOrThrow(String name) {
        return ValueUtility.toLongOrThrow(getStringOrEmpty(name));
    }

    public Long getLongAllowBlankOrThrow(String name, String message) {
        return ValueUtility.toLongAllowBlankOrThrow(getStringOrEmpty(name), message);
    }

    public Long getLongAllowBlankOrThrow(String name) {
        return ValueUtility.toLongAllowBlankOrThrow(getStringOrEmpty(name));
    }

    public Long getLongOrNull(List<String> names) {
        return ValueUtility.toLongOrNull(getStringOrEmpty(names));
    }

    public long getLongOrThrow(List<String> names, String message) {
        return ValueUtility.toLongOrThrow(getStringOrEmpty(names), message);
    }

    public long getLongOrThrow(List<String> names) {
        return ValueUtility.toLongOrThrow(getStringOrEmpty(names));
    }

    public Long getLongAllowBlankOrThrow(List<String> names, String message) {
        return ValueUtility.toLongAllowBlankOrThrow(getStringOrEmpty(names), message);
    }

    public Long getLongAllowBlankOrThrow(List<String> names) {
        return ValueUtility.toLongAllowBlankOrThrow(getStringOrEmpty(names));
    }

    // =================================================================================================================

    public BigDecimal getDecimalOrNull(String name) {
        return ValueUtility.toDecimalOrNull(getStringOrEmpty(name));
    }

    public BigDecimal getDecimalOrThrow(String name, String message) {
        return ValueUtility.toDecimalOrThrow(getStringOrEmpty(name), message);
    }

    public BigDecimal getDecimalOrThrow(String name) {
        return ValueUtility.toDecimalOrThrow(getStringOrEmpty(name));
    }

    public BigDecimal getDecimalAllowBlankOrThrow(String name, String message) {
        return ValueUtility.toDecimalAllowBlankOrThrow(getStringOrEmpty(name), message);
    }

    public BigDecimal getDecimalAllowBlankOrThrow(String name) {
        return ValueUtility.toDecimalAllowBlankOrThrow(getStringOrEmpty(name));
    }

    public BigDecimal getDecimalOrNull(List<String> names) {
        return ValueUtility.toDecimalOrNull(getStringOrEmpty(names));
    }

    public BigDecimal getDecimalOrThrow(List<String> names, String message) {
        return ValueUtility.toDecimalOrThrow(getStringOrEmpty(names), message);
    }

    public BigDecimal getDecimalOrThrow(List<String> names) {
        return ValueUtility.toDecimalOrThrow(getStringOrEmpty(names));
    }

    public BigDecimal getDecimalAllowBlankOrThrow(List<String> names, String message) {
        return ValueUtility.toDecimalAllowBlankOrThrow(getStringOrEmpty(names), message);
    }

    public BigDecimal getDecimalAllowBlankOrThrow(List<String> names) {
        return ValueUtility.toDecimalAllowBlankOrThrow(getStringOrEmpty(names));
    }

    // =================================================================================================================

    public LocalDateTime getDateTimeOrNull(String name) {
        return ValueUtility.toDateTimeOrNull(getStringOrEmpty(name));
    }

    public LocalDateTime getDateTimeOrThrow(String name, String message) {
        return ValueUtility.toDateTimeOrThrow(getStringOrEmpty(name), message);
    }

    public LocalDateTime getDateTimeOrThrow(String name) {
        return ValueUtility.toDateTimeOrThrow(getStringOrEmpty(name));
    }

    public LocalDateTime getDateTimeAllowBlankOrThrow(String name, String message) {
        return ValueUtility.toDateTimeAllowBlankOrThrow(getStringOrEmpty(name), message);
    }

    public LocalDateTime getDateTimeAllowBlankOrThrow(String name) {
        return ValueUtility.toDateTimeAllowBlankOrThrow(getStringOrEmpty(name));
    }

    public LocalDateTime getDateTimeOrNull(List<String> names) {
        return ValueUtility.toDateTimeOrNull(getStringOrEmpty(names));
    }

    public LocalDateTime getDateTimeOrThrow(List<String> names, String message) {
        return ValueUtility.toDateTimeOrThrow(getStringOrEmpty(names), message);
    }

    public LocalDateTime getDateTimeOrThrow(List<String> names) {
        return ValueUtility.toDateTimeOrThrow(getStringOrEmpty(names));
    }

    public LocalDateTime getDateTimeAllowBlankOrThrow(List<String> names, String message) {
        return ValueUtility.toDateTimeAllowBlankOrThrow(getStringOrEmpty(names), message);
    }

    public LocalDateTime getDateTimeAllowBlankOrThrow(List<String> names) {
        return ValueUtility.toDateTimeAllowBlankOrThrow(getStringOrEmpty(names));
    }

    // =================================================================================================================

    public LocalDate getDateOrNull(String name) {
        return ValueUtility.toDateOrNull(getStringOrEmpty(name));
    }

    public LocalDate getDateOrThrow(String name, String message) {
        return ValueUtility.toDateOrThrow(getStringOrEmpty(name), message);
    }

    public LocalDate getDateOrThrow(String name) {
        return ValueUtility.toDateOrThrow(getStringOrEmpty(name));
    }

    public LocalDate getDateAllowBlankOrThrow(String name, String message) {
        return ValueUtility.toDateAllowBlankOrThrow(getStringOrEmpty(name), message);
    }

    public LocalDate getDateAllowBlankOrThrow(String name) {
        return ValueUtility.toDateAllowBlankOrThrow(getStringOrEmpty(name));
    }

    public LocalDate getDateOrNull(List<String> names) {
        return ValueUtility.toDateOrNull(getStringOrEmpty(names));
    }

    public LocalDate getDateOrThrow(List<String> names, String message) {
        return ValueUtility.toDateOrThrow(getStringOrEmpty(names), message);
    }

    public LocalDate getDateOrThrow(List<String> names) {
        return ValueUtility.toDateOrThrow(getStringOrEmpty(names));
    }

    public LocalDate getDateAllowBlankOrThrow(List<String> names, String message) {
        return ValueUtility.toDateAllowBlankOrThrow(getStringOrEmpty(names), message);
    }

    public LocalDate getDateAllowBlankOrThrow(List<String> names) {
        return ValueUtility.toDateAllowBlankOrThrow(getStringOrEmpty(names));
    }

    // =================================================================================================================

    public LocalTime getTimeOrNull(String name) {
        return ValueUtility.toTimeOrNull(getStringOrEmpty(name));
    }

    public LocalTime getTimeOrThrow(String name, String message) {
        return ValueUtility.toTimeOrThrow(getStringOrEmpty(name), message);
    }

    public LocalTime getTimeOrThrow(String name) {
        return ValueUtility.toTimeOrThrow(getStringOrEmpty(name));
    }

    public LocalTime getTimeAllowBlankOrThrow(String name, String message) {
        return ValueUtility.toTimeAllowBlankOrThrow(getStringOrEmpty(name), message);
    }

    public LocalTime getTimeAllowBlankOrThrow(String name) {
        return ValueUtility.toTimeAllowBlankOrThrow(getStringOrEmpty(name));
    }

    public LocalTime getTimeOrNull(List<String> names) {
        return ValueUtility.toTimeOrNull(getStringOrEmpty(names));
    }

    public LocalTime getTimeOrThrow(List<String> names, String message) {
        return ValueUtility.toTimeOrThrow(getStringOrEmpty(names), message);
    }

    public LocalTime getTimeOrThrow(List<String> names) {
        return ValueUtility.toTimeOrThrow(getStringOrEmpty(names));
    }

    public LocalTime getTimeAllowBlankOrThrow(List<String> names, String message) {
        return ValueUtility.toTimeAllowBlankOrThrow(getStringOrEmpty(names), message);
    }

    public LocalTime getTimeAllowBlankOrThrow(List<String> names) {
        return ValueUtility.toTimeAllowBlankOrThrow(getStringOrEmpty(names));
    }
}
