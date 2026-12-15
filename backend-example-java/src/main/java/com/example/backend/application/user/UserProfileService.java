package com.example.backend.application.user;

import com.example.backend.application.ApplicationException;
import com.example.backend.application.sys.lock.LockHandle;
import com.example.backend.application.sys.lock.LockKeyConstants;
import com.example.backend.application.sys.lock.LockService;
import com.example.backend.application.ext.SmsGateway;
import com.example.backend.domain.user.User;
import com.example.backend.application.user.repository.UserRepository;
import com.example.backend.domain.user.UserUniquenessValidator;
import com.example.backend.utility.IdentifierUtility;
import com.example.backend.utility.ValueUtility;
import org.springframework.stereotype.Component;

import java.security.SecureRandom;
import java.util.concurrent.ConcurrentHashMap;

/**
 * 用户资料 Service
 */
@Component
public class UserProfileService {

    private final UserRepository userRepository;
    private final UserUniquenessValidator userUniquenessValidator;
    private final SmsGateway smsGateway;
    private final LockService lockService;

    private final ConcurrentHashMap<String, String> mobileCodeMap = new ConcurrentHashMap<>();    // 手机验证码缓存，无过期策略，仅供演示使用

    public UserProfileService(
            UserRepository userRepository,
            UserUniquenessValidator userUniquenessValidator,
            SmsGateway smsGateway,
            LockService lockService
    ) {
        this.userRepository = userRepository;
        this.userUniquenessValidator = userUniquenessValidator;
        this.smsGateway = smsGateway;
        this.lockService = lockService;
    }

    /**
     * 注册，仅演示使用，未防止恶意注册功能
     */
    public String register(String username, String password, String nickname) {
        try (LockHandle lock = lockService.lock(LockKeyConstants.USER)) {
            User user = User.register(IdentifierUtility.generateUUIDv7(), username, password, nickname, userUniquenessValidator);
            userRepository.insert(user);
            return user.getId();
        }
    }

    /**
     * 修改密码
     */
    public void changePassword(String userId, String oldPassword, String newPassword) {
        User user = userRepository.findByIdOrThrow(userId);
        user.changePassword(oldPassword, newPassword);
        userRepository.update(user);
    }

    /**
     * 修改昵称
     */
    public void changeNickname(String userId, String nickname) {
        try (LockHandle lock = lockService.lock(LockKeyConstants.USER)) {
            User user = userRepository.findByIdOrThrow(userId);
            user.changeNickname(nickname, userUniquenessValidator);
            userRepository.update(user);
        }
    }

    private static final SecureRandom SECURE_RANDOM = new SecureRandom();

    /**
     * 发送手机验证码
     */
    public void sendMobileCode(String userId) {
        User user = userRepository.findByIdOrThrow(userId);
        if (ValueUtility.isBlank(user.getMobile())) {
            throw new ApplicationException("用户未绑定手机，无法发送验证码");
        }

        String code = "%06d".formatted(SECURE_RANDOM.nextInt(1_000_000));
        mobileCodeMap.put(user.getId() + "_" + user.getMobile(), code);
        smsGateway.sendCode(user.getMobile(), code);
    }

    /**
     * 绑定手机
     */
    public void bindMobile(String userId, String mobile, String code) {
        if (ValueUtility.isBlank(code)) {
            throw new ApplicationException("验证码不能为空");
        }

        User user = userRepository.findByIdOrThrow(userId);
        String key = user.getId() + "_" + mobile;
        if (!mobileCodeMap.getOrDefault(key, "").equals(code)) {
            throw new ApplicationException("验证码错误");
        }

        user.changeMobile(mobile, userUniquenessValidator);
        userRepository.update(user);
        mobileCodeMap.remove(key);
    }
}
