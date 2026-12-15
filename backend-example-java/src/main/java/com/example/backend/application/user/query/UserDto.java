package com.example.backend.application.user.query;

import com.example.backend.utility.ValueUtility;

import java.time.LocalDateTime;

/**
 * 用户 DTO
 */
public class UserDto {

    private String id;
    private String username;
    private String nickname;
    private String mobile;
    private boolean isAdmin;
    private LocalDateTime createdAt;
    private LocalDateTime updatedAt;

    public String getId() {
        return id;
    }

    public String getUsername() {
        return username;
    }

    public String getNickname() {
        return nickname;
    }

    public String getMobile() {
        return mobile;
    }

    public boolean getIsAdmin() { return isAdmin; }

    public LocalDateTime getCreatedAt() {
        return createdAt;
    }

    public LocalDateTime getUpdatedAt() {
        return updatedAt;
    }

    public UserDto(
            String id, String username, String nickname, String mobile, boolean isAdmin, LocalDateTime createdAt,
            LocalDateTime updatedAt
    ) {
        id = ValueUtility.requireNotBlank(id);
        username = ValueUtility.emptyIfNull(username);
        nickname = ValueUtility.emptyIfNull(nickname);
        mobile = ValueUtility.emptyIfNull(mobile);
        createdAt = ValueUtility.requireNonNull(createdAt);

        this.id = id;
        this.username = username;
        this.nickname = nickname;
        this.mobile = mobile;
        this.isAdmin = isAdmin;
        this.createdAt = createdAt;
        this.updatedAt = updatedAt;
    }
}
