package com.example.backend.application.user;

import com.example.backend.application.ApplicationException;
import com.example.backend.domain.user.User;
import com.example.backend.application.user.repository.UserRepository;
import com.example.backend.utility.CryptoUtility;
import com.example.backend.utility.ValueUtility;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;

import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;

/**
 * 用户认证 Service
 */
@Component
public class UserAuthService {

    // access-token-ttl 业务上限：30 天，防止配置笔误产生超长期凭证（无状态 JWT 签发后无法撤销）
    private static final int ACCESS_TOKEN_TTL_MAX_MINUTE = 30 * 24 * 60;

    private final UserRepository userRepository;
    private final String accessTokenJwtSecret;
    private final int accessTokenTtlMinute;

    public UserAuthService(
            UserRepository userRepository,
            @Value("${app.access-token-jwt-secret}") String accessTokenJwtSecret,
            @Value("${app.access-token-ttl}") String accessTokenTtl) {
        this.userRepository = userRepository;
        this.accessTokenJwtSecret = accessTokenJwtSecret;
        try {
            this.accessTokenTtlMinute = ValueUtility.ttlToMinute(accessTokenTtl);
        } catch (Exception ex) {
            throw new ApplicationException("app.access-token-ttl 配置错误: " + ex.getMessage(), ex);
        }
        if (this.accessTokenTtlMinute > ACCESS_TOKEN_TTL_MAX_MINUTE) {
            throw new ApplicationException("app.access-token-ttl 超出业务上限（30 天）");
        }
    }

    /**
     * 登录，返回 AccessToken
     */
    public String login(String username, String password) {
        User user = userRepository.findByUsername(username).orElseThrow(() -> new ApplicationException("用户不存在"));
        if (!user.isPasswordMatch(password)) {
            throw new ApplicationException("密码错误");
        }
        Map<String, String> payload = new HashMap<>();
        payload.put("id", user.getId());
        return CryptoUtility.jwtEncode(
                payload,
                accessTokenJwtSecret,
                LocalDateTime.now().plusMinutes(accessTokenTtlMinute)
        );
    }

    /**
     * 根据 AccessToken 获取登录用户 Id
     */
    public String getLoginUserId(String accessToken) {
        if (ValueUtility.isBlank(accessToken)) {
            return "";
        }

        try {
            Map<String, ?> payload = CryptoUtility.jwtDecode(accessToken, accessTokenJwtSecret);
            // return String.valueOf(payload.get("id"));    // 不存在时返回字符串 "null"
            return Objects.toString(payload.get("id"), "");
        } catch (Exception ex) {
            return "";
        }
    }
}
