package com.example.backend.adapter.driven.ext;

import com.example.backend.application.ext.SmsClient;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Component;

/**
 * 短信 Client 接口 Adapter
 */
@Component
public class SmsClientAdapter implements SmsClient {

    private static final Logger logger = LoggerFactory.getLogger(SmsClientAdapter.class);

    @Override
    public void sendCode(String mobile, String code) {
        logger.info("发送手机验证码 {} 到 {}", code, mobile);
    }
}
