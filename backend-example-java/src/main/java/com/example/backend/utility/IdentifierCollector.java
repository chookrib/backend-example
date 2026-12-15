package com.example.backend.utility;

import java.util.HashSet;
import java.util.List;
import java.util.Objects;
import java.util.Set;
import java.util.function.Function;
import java.util.stream.Collectors;

/**
 * 标识收集器
 */
public class IdentifierCollector {

    private final Set<String> values = new HashSet<>();

    private IdentifierCollector() {
    }

    /**
     * 静态工厂方法
     */
    public static IdentifierCollector of() {
        return new IdentifierCollector();
    }

    /**
     * 返回所有收集的值，返回不可变视图，防止外部修改
     */
    public Set<String> toSet() {
        // return Collections.unmodifiableSet(values);
        return values.stream()
                .filter(s -> !ValueUtility.isBlank(s))
                .collect(Collectors.toUnmodifiableSet());
    }

    /**
     * 返回所有收集的值，返回不可变视图，防止外部修改
     */
    public List<String> toList() {
        // return Collections.unmodifiableSet(values);
        return values.stream()
                .filter(s -> !ValueUtility.isBlank(s))
                .toList();
    }

    /**
     * 收集单个 Identifier 值
     */
    public IdentifierCollector add(String value) {
        this.values.add(value);
        return this;
    }

    /**
     * 收集多个 Identifier 值
     */
    public IdentifierCollector addAll(List<String> values) {
        if (values == null) {
            return this;
        }
        this.values.addAll(values);
        return this;
    }

    /**
     * 收集单个 Identifier 值
     */
    public <E> IdentifierCollector extract(List<E> items, Function<E, String> extractor) {
        if (items == null || items.isEmpty()) {
            return this;
        }
        Set<String> collected = items.stream()
                .filter(Objects::nonNull)
                .map(extractor)
                .filter(Objects::nonNull)
                .collect(Collectors.toCollection(HashSet::new));
        this.values.addAll(collected);
        return this;
    }

    /**
     * 收集 List<String> 值
     */
    public <E> IdentifierCollector extractAll(List<E> items, Function<E, List<String>> extractor) {
        if (items == null || items.isEmpty()) {
            return this;
        }
        Set<String> collected = items.stream()
                .filter(Objects::nonNull)
                .map(extractor)
                .filter(Objects::nonNull)
                .flatMap(List::stream)
                .filter(Objects::nonNull)
                .collect(Collectors.toCollection(HashSet::new));
        this.values.addAll(collected);
        return this;
    }
}
