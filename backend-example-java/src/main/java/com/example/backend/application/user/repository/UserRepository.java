package com.example.backend.application.user.repository;

import com.example.backend.domain.user.User;

import java.util.List;
import java.util.Optional;

/**
 * 用户 Repository 接口
 */
public interface UserRepository {

    /**
     * 插入
     */
    int insert(User entity);

    /**
     * 更新
     */
    int update(User entity);

    /**
     * 根据 id 删除
     */
    int deleteById(String entityId);

    /**
     * 根据 id 查询，找不到返回 null
     */
    Optional<User> findById(String entityId);

    /**
     * 根据 id 集合查询
     */
    List<User> findByIds(List<String> entityIds);

    /**
     * 根据用户名查询，找不到返回 null
     */
    Optional<User> findByUsername(String username);

    // =================================================================================================================

    /**
     * 用户名是否存在
     */
    boolean existsByUsername(String username);

    /**
     * 昵称是否存在
     */
    boolean existsByNickname(String nickname);

    /**
     * 手机号是否存在
     */
    boolean existsByMobile(String mobile);
}

