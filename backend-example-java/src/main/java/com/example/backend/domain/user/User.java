package com.example.backend.domain.user;

import com.example.backend.domain.DomainException;
import com.example.backend.utility.CryptoUtility;
import com.example.backend.utility.ValueUtility;

import java.time.LocalDateTime;
import java.util.Optional;

/**
 * 用户 Entity
 */
public class User {

    private String id;
    private String username;
    private String password;                    // 加密后的密码
    private String nickname;
    private String mobile;
    private boolean isAdmin;
    private LocalDateTime createdAt;
    private LocalDateTime updatedAt;

    public String getId() { return id; }

    public String getUsername() { return username; }

    public String getPassword() { return password; }

    public String getNickname() { return nickname; }

    public String getMobile() { return mobile; }

    public boolean getIsAdmin() { return isAdmin; }

    public LocalDateTime getCreatedAt() { return createdAt; }

    public Optional<LocalDateTime> getUpdatedAt() { return Optional.ofNullable(updatedAt); }

    private User() {
    }

    /**
     * 重建
     */
    public static User reconstitute(
            String id, String username, String password, String nickname, String mobile, boolean isAdmin,
            LocalDateTime createdAt, LocalDateTime updatedAt) {
        id = ValueUtility.requireNotBlank(id);
        username = ValueUtility.emptyIfNull(username);
        password = ValueUtility.emptyIfNull(password);
        nickname = ValueUtility.emptyIfNull(nickname);
        mobile = ValueUtility.emptyIfNull(mobile);
        createdAt = ValueUtility.requireNonNull(createdAt);

        User user = new User();
        user.id = id;
        user.username = username;
        user.password = password;
        user.nickname = nickname;
        user.mobile = mobile;
        user.isAdmin = isAdmin;
        user.createdAt = createdAt;
        user.updatedAt = updatedAt;
        return user;
    }

    /**
     * 注册
     */
    public static User register(
            String id, String username, String password, String nickname) {
        id = ValueUtility.requireNotBlank(id, "用户 Id 不能为空");
        username = ValueUtility.requireNotBlank(username, "用户名不能为空");
        password = ValueUtility.requireNotBlank(password, "密码不能为空");
        nickname = ValueUtility.requireNotBlank(nickname, "昵称不能为空");
        String passwordHash = CryptoUtility.md5Encode(password);    // 仅演示用，可被彩虹表破解
        String mobile = "";
        boolean isAdmin = false;
        LocalDateTime createdAt = ValueUtility.getCurrentDateTimeMs();
        LocalDateTime updatedAt = null;

        User user = new User();
        user.id = id;
        user.username = username;
        user.password = passwordHash;
        user.nickname = nickname;
        user.mobile = mobile;
        user.isAdmin = isAdmin;
        user.createdAt = createdAt;
        user.updatedAt = updatedAt;
        return user;
    }

    /**
     * 检查密码是否匹配
     */
    public boolean isPasswordMatch(String password) {
        if (ValueUtility.isBlank(password)) {
            return false;   // 空密码永远返回否
        }
        return this.password.equals(CryptoUtility.md5Encode(password));     // 仅演示用，可被彩虹表破解
    }

    /**
     * 设置是否管理员
     */
    public void setAdmin(boolean isAdmin) {
        this.isAdmin = isAdmin;
        this.updatedAt = ValueUtility.getCurrentDateTimeMs();
    }

    /**
     * 修改密码
     */
    public void changePassword(String oldPassword, String newPassword) {
        oldPassword = ValueUtility.requireNotBlank(oldPassword, "旧密码不能为空");
        newPassword = ValueUtility.requireNotBlank(newPassword, "新密码不能为空");
        if (!isPasswordMatch(oldPassword)) {
            throw new DomainException("密码错误");
        }
        String passwordHash = CryptoUtility.md5Encode(newPassword);     // 仅演示用，可被彩虹表破解
        LocalDateTime updatedAt = ValueUtility.getCurrentDateTimeMs();

        this.password = passwordHash;
        this.updatedAt = updatedAt;
    }

    /**
     * 修改昵称
     */
    public void changeNickname(String nickname) {
        nickname = ValueUtility.requireNotBlank(nickname, "昵称不能为空");
        LocalDateTime updatedAt = ValueUtility.getCurrentDateTimeMs();

        this.nickname = nickname;
        this.updatedAt = updatedAt;
    }

    /**
     * 修改手机，为空时解绑手机
     */
    public void changeMobile(String mobile) {
        mobile = ValueUtility.emptyIfNull(mobile);
        LocalDateTime updatedAt = ValueUtility.getCurrentDateTimeMs();

        this.mobile = mobile;
        this.updatedAt = updatedAt;
    }

    /**
     * 创建用户
     */
    public static User create(
            String id, String username, String password, String nickname, String mobile, boolean isAdmin
        ) {
        id = ValueUtility.requireNotBlank(id, "用户 Id 不能为空");
        username = ValueUtility.requireNotBlank(username, "用户名不能为空");
        password = ValueUtility.requireNotBlank(password, "密码不能为空");
        String passwordHashed = CryptoUtility.md5Encode(password);      // 仅演示用，可被彩虹表破解
        nickname = ValueUtility.requireNotBlank(nickname, "昵称不能为空");
        mobile = ValueUtility.emptyIfNull(mobile);
        LocalDateTime createdAt = ValueUtility.getCurrentDateTimeMs();
        LocalDateTime updatedAt = null;

        User user = new User();
        user.id = id;
        user.username = username;
        user.password = passwordHashed;
        user.nickname = nickname;
        user.mobile = mobile;
        user.isAdmin = isAdmin;
        user.createdAt = createdAt;
        user.updatedAt = updatedAt;
        return user;
    }

    /**
     * 修改用户
     */
    public void update(
            String username, String nickname, String mobile, boolean isAdmin
    ) {
        username = ValueUtility.requireNotBlank(username, "用户名不能为空");
        nickname = ValueUtility.requireNotBlank(nickname, "昵称不能为空");
        mobile = ValueUtility.emptyIfNull(mobile);
        LocalDateTime updatedAt = ValueUtility.getCurrentDateTimeMs();

        this.username = username;
        this.nickname = nickname;
        this.mobile = mobile;
        this.isAdmin = isAdmin;
        this.updatedAt = updatedAt;
    }
}
