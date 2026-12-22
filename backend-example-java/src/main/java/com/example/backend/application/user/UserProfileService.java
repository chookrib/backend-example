package com.example.backend.application.user;

import com.example.backend.application.ApplicationException;
import com.example.backend.application.ext.SmsClient;
import com.example.backend.application.sys.lock.LockHandle;
import com.example.backend.application.sys.lock.LockKeyConstants;
import com.example.backend.application.sys.lock.LockService;
import com.example.backend.application.user.repository.UserRepository;
import com.example.backend.domain.user.User;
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
    private final SmsClient smsClient;
    private final LockService lockService;

    private final ConcurrentHashMap<String, String> mobileCodeMap = new ConcurrentHashMap<>();    // 手机验证码缓存，无过期策略，仅供演示使用

    public UserProfileService(
            UserRepository userRepository,
            SmsClient smsClient,
            LockService lockService
    ) {
        this.userRepository = userRepository;
        this.smsClient = smsClient;
        this.lockService = lockService;
    }

    /**
     * 注册，仅演示使用，未防止恶意注册功能
     */
    public String register(String username, String password, String nickname) {
        try (LockHandle lock = lockService.lock(LockKeyConstants.USER)) {
            User user = User.register(IdentifierUtility.generateUUIDv7(), username, password, nickname);
            if (userRepository.existsByUsername(username)) {
                throw new ApplicationException("用户名已存在");
            }
            if (userRepository.existsByNickname(nickname)) {
                throw new ApplicationException("昵称已存在");
            }
            userRepository.insert(user);
            return user.getId();
        }
    }

    /**
     * 修改密码
     */
    public void changePassword(String userId, String oldPassword, String newPassword) {
        User user = userRepository.findById(userId).orElseThrow(() -> new ApplicationException("用户不存在"));
        user.changePassword(oldPassword, newPassword);
        userRepository.update(user);
    }

    /**
     * 修改昵称
     */
    public void changeNickname(String userId, String nickname) {
        try (LockHandle lock = lockService.lock(LockKeyConstants.USER)) {
            User user = userRepository.findById(userId).orElseThrow(() -> new ApplicationException("用户不存在"));
            String nicknameOld = user.getNickname();
            user.changeNickname(nickname);
            if (!user.getNickname().equalsIgnoreCase(nicknameOld)
                    && userRepository.existsByNickname(user.getNickname())) {
                throw new ApplicationException("昵称已存在");
            }
            userRepository.update(user);
        }
    }

    private static final SecureRandom SECURE_RANDOM = new SecureRandom();

    /**
     * 发送手机验证码
     */
    public void sendMobileCode(String userId, String mobile) {
        mobile = ValueUtility.requireNotBlank(mobile, "手机号码不能为空");
        User user = userRepository.findById(userId).orElseThrow(() -> new ApplicationException("用户不存在"));

        String code = "%06d".formatted(SECURE_RANDOM.nextInt(1_000_000));
        mobileCodeMap.put(user.getId() + "_" + mobile, code);
        smsClient.sendCode(mobile, code);
    }

    /**
     * 绑定手机
     */
    public void bindMobile(String userId, String mobile, String code) {
        mobile = ValueUtility.requireNotBlank(mobile, "手机号码不能为空");
        code = ValueUtility.requireNotBlank(code, "验证码不能为空");
        User user = userRepository.findById(userId).orElseThrow(() -> new ApplicationException("用户不存在"));

        String key = user.getId() + "_" + mobile;
        if (!mobileCodeMap.getOrDefault(key, "").equals(code)) {
            throw new ApplicationException("验证码错误");
        }

        if (user.getMobile().equalsIgnoreCase(mobile)) {
            return;
        }

        try (LockHandle lock = lockService.lock(LockKeyConstants.USER)) {
            user.changeMobile(mobile);
            if (userRepository.existsByMobile(mobile)) {
                throw new ApplicationException("手机号已存在");
            }

            userRepository.update(user);
        }

        mobileCodeMap.remove(key);
    }

    /**
     * 解绑手机
     */
    public void unbindMobile(String userId) {
        User user = userRepository.findById(userId).orElseThrow(() -> new ApplicationException("用户不存在"));

        user.changeMobile("");
        userRepository.update(user);
    }
}
