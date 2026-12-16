package com.example.backend.application.ext;

/**
 * 短信 Client 接口
 */
public interface SmsClient {

    /**
     * 发送验证码
     */
    void sendCode(String mobile, String code);
}
