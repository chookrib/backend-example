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
    void insert(User entity);

    /**
     * 更新
     */
    void update(User entity);

    /**
     * 根据 id 删除
     */
    void deleteById(String id);

    /**
     * 根据 id 查询，找不到返回 null
     */
    Optional<User> findById(String id);

    /**
     * 根据 id 查询，找不到抛出异常
     */
    User findByIdOrThrow(String id);

    /**
     * 根据 id 集合查询
     */
    List<User> findByIds(List<String> ids);

    /**
     * 根据用户名查询，找不到返回 null
     */
    User findByUsername(String username);

    // =================================================================================================================

    /**
     * 用户名是否可用
     */
    boolean existsByUsername(String username);

    /**
     * 昵称是否可用
     */
    boolean existsByNickname(String nickname);

    /**
     * 手机号是否可用
     */
    boolean existsByMobile(String mobile);
}

