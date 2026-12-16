package com.example.backend.application.user;

import com.example.backend.application.ApplicationException;
import com.example.backend.application.sys.lock.LockHandle;
import com.example.backend.application.sys.lock.LockKeyConstants;
import com.example.backend.application.sys.lock.LockService;
import com.example.backend.application.user.repository.UserRepository;
import com.example.backend.domain.user.User;
import com.example.backend.utility.IdentifierUtility;
import com.example.backend.utility.ValueUtility;
import org.springframework.stereotype.Component;

/**
 * 用户管理 Service
 */
@Component
public class UserManageService {

    private final UserRepository userRepository;
    private final LockService lockService;

    public UserManageService(
            UserRepository userRepository,
            LockService lockService
    ) {
        this.userRepository = userRepository;
        this.lockService = lockService;
    }

    /**
     * 设置用户管理员状态
     */
    public void setAdmin(String id, boolean isAdmin) {
        User user = userRepository.findById(id).orElseThrow(() ->new ApplicationException("用户不存在"));
        user.setAdmin(isAdmin);
        userRepository.update(user);
    }

    /**
     * 创建用户
     */
    public String createUser(String username, String password, String nickname, String mobile, boolean isAdmin) {
        try (LockHandle lock = lockService.lock(LockKeyConstants.USER)) {
            User user = User.create(
                    IdentifierUtility.generateUUIDv7(), username, password, nickname, mobile, isAdmin
            );
            if (userRepository.existsByUsername(user.getUsername())) {
                throw new ApplicationException("用户名已存在");
            }
            if (userRepository.existsByNickname(user.getNickname())) {
                throw new ApplicationException("昵称已存在");
            }
            if (!ValueUtility.isBlank(user.getMobile()) && userRepository.existsByMobile(user.getMobile())) {
                throw new ApplicationException("手机号已存在");
            }
            userRepository.insert(user);
            return user.getId();
        }
    }

    /**
     * 修改用户
     */
    public void updateUser(String id, String username, String nickname, String mobile, boolean isAdmin) {
        try (LockHandle lock = lockService.lock(LockKeyConstants.USER)) {
            User user = userRepository.findById(id).orElseThrow(() ->new ApplicationException("用户不存在"));
            String usernameOld = user.getUsername();
            String nicknameOld = user.getNickname();
            String mobileOld = user.getMobile();
            user.update(username, nickname, mobile, isAdmin);
            if (!user.getUsername().equalsIgnoreCase(usernameOld)
                    &&  userRepository.existsByUsername(user.getUsername())) {
                throw new ApplicationException("用户名已存在");
            }
            if (!user.getNickname().equalsIgnoreCase(nicknameOld)
                    && userRepository.existsByNickname(user.getNickname())) {
                throw new ApplicationException("昵称已存在");
            }
            if (!user.getMobile().equalsIgnoreCase(mobileOld) && !ValueUtility.isBlank(user.getMobile()) &&
                    userRepository.existsByMobile(user.getMobile())) {
                throw new ApplicationException("手机号已存在");
            }
            userRepository.update(user);
        }
    }

    /**
     * 删除用户
     */
    public void deleteUser(String id) {
        User user = userRepository.findById(id).orElseThrow(() ->new ApplicationException("用户不存在"));
        userRepository.deleteById(id);
    }
}
