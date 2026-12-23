package com.example.backend.application.user.query;

import java.util.LinkedHashMap;
import java.util.List;
import java.util.Optional;

/**
 * 用户 Query Handler 接口
 */
public interface UserQueryHandler {

    /**
     * 根据 id 查询，找不到返回 Optional.empty()
     */
    Optional<UserDto> queryById(String id);

    /**
     * 查询记录数
     */
    int queryCount(UserQueryCriteria criteria);

    /**
     * 查询
     */
    List<UserDto> query(UserQueryCriteria criteria, LinkedHashMap<String, Boolean> sortOptions);

    /**
     * 分页查询
     */
    List<UserDto> queryPage(int pageNum, int pageSize, UserQueryCriteria criteria, LinkedHashMap<String, Boolean> sortOptions);
}
