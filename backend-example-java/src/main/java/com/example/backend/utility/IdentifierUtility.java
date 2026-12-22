package com.example.backend.utility;

import com.fasterxml.uuid.Generators;

/**
 * Identifier Utility
 */
public class IdentifierUtility {

    // /**
    //  * 生成 UUID v1
    //  */
    // public static String generateUUIDv1() {
    //     return Generators.timeBasedGenerator().generate().toString();
    // }

    /**
     * 生成 UUID v4
     */
    public static String generateUUIDv4() {
        return java.util.UUID.randomUUID().toString();
    }

    // /**
    //  * 生成 UUID v6
    //  */
    // public static String generateUUIDv6() {
    //     return Generators.timeBasedReorderedGenerator().generate().toString();
    // }

    /**
     * 生成 UUID v7
     */
    public static String generateUUIDv7() {
        return Generators.timeBasedEpochGenerator().generate().toString();
    }
}
