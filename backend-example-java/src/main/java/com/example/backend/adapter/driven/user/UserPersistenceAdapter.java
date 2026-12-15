package com.example.backend.adapter.driven.user;

import com.example.backend.adapter.driven.DatabaseAdapter;
import com.example.backend.adapter.driven.PersistenceException;
import com.example.backend.application.user.query.UserDto;
import com.example.backend.application.user.query.UserQueryCriteria;
import com.example.backend.application.user.query.UserQueryHandler;
import com.example.backend.application.user.query.UserQuerySortFields;
import com.example.backend.application.user.repository.UserRepository;
import com.example.backend.domain.user.User;
import com.example.backend.utility.CryptoUtility;
import com.example.backend.utility.ValueUtility;
import org.springframework.dao.support.DataAccessUtils;
import org.springframework.stereotype.Component;

import java.sql.ResultSet;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.*;

/**
 * 用户持久化 Adapter
 */
@Component
public class UserPersistenceAdapter implements UserRepository, UserQueryHandler {

    private final DatabaseAdapter databaseAdapter;
    private final String tableName;

    public UserPersistenceAdapter(DatabaseAdapter databaseAdapter) {
        this.databaseAdapter = databaseAdapter;
        // 每次启动生成唯一表名
        this.tableName = "t_user_" + LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyyMMddHHmmss"));
        // 创建表及默认管理员
        this.databaseAdapter.getJdbcTemplate().execute("""
                CREATE TABLE IF NOT EXISTS %s
                (
                    u_id TEXT PRIMARY KEY,
                    u_username TEXT,
                    u_password TEXT,
                    u_nickname TEXT,
                    u_mobile TEXT,
                    u_is_admin INTEGER,
                    u_created_at TEXT,
                    u_updated_at TEXT
                )
                """.formatted(this.tableName)
        );
        this.databaseAdapter.getJdbcTemplate().execute(
                "DELETE FROM %s WHERE LOWER(u_username) = 'admin'".formatted(this.tableName)
        );
        this.databaseAdapter.getJdbcTemplate().update("""
                        INSERT INTO %s (
                            u_id, u_username, u_password, u_nickname, u_mobile, u_is_admin, u_created_at, u_updated_at
                        ) VALUES (
                            '0', 'admin', ?, '管理员', '', 1, DATETIME('now', 'localtime'), DATETIME('now', 'localtime')
                        )
                        """.formatted(this.tableName),
                CryptoUtility.md5Encode("password")
        );
    }

    // =================================================================================================================
    // UserRepository

    // /**
    //  * 转换成 Entity
    //  */
    // private User toEntity(SqlRowSet sqlRowSet) {
    //     return User.reconstitute(
    //             sqlRowSet.getString("u_id"),
    //             sqlRowSet.getString("u_username"),
    //             sqlRowSet.getString("u_password"),
    //             sqlRowSet.getString("u_nickname"),
    //             sqlRowSet.getString("u_mobile"),
    //             sqlRowSet.getBoolean("u_is_admin"),
    //             ValueUtility.toDateTimeOrNull(sqlRowSet.getString("u_created_at")),
    //             ValueUtility.toDateTimeOrNull(sqlRowSet.getString("u_updated_at"))
    //     );
    // }

    /**
     * 转换成 Entity
     */
    private User toEntity(ResultSet rs) {
        try {
            return User.reconstitute(
                    rs.getString("u_id"),
                    rs.getString("u_username"),
                    rs.getString("u_password"),
                    rs.getString("u_nickname"),
                    rs.getString("u_mobile"),
                    rs.getBoolean("u_is_admin"),
                    ValueUtility.toDateTimeOrNull(rs.getString("u_created_at")),
                    ValueUtility.toDateTimeOrNull(rs.getString("u_updated_at"))
            );
        } catch (Exception ex) {
            throw new PersistenceException("重建 User 失败", ex);
        }
    }

    @Override
    public void insert(User entity) {
        databaseAdapter.getJdbcTemplate().update("""
                        INSERT INTO %s (
                            u_id,
                            u_username,
                            u_password,
                            u_nickname,
                            u_mobile,
                            u_is_admin,
                            u_created_at,
                            u_updated_at
                        ) VALUES (
                            ?, ?, ?, ?, ?, ?, ?, ?
                        )
                        """.formatted(tableName),
                entity.getId(),
                entity.getUsername(),
                entity.getPassword(),
                entity.getNickname(),
                entity.getMobile(),
                entity.getIsAdmin(),
                ValueUtility.formatDateTime(entity.getCreatedAt()),
                ValueUtility.formatDateTime(entity.getUpdatedAt().orElse(null))
        );
    }

    @Override
    public void update(User entity) {
        databaseAdapter.getJdbcTemplate().update("""
                        UPDATE %s
                            SET
                                u_username = ?,
                                u_password = ?,
                                u_nickname = ?,
                                u_mobile = ?,
                                u_is_admin = ?,
                                u_created_at = ?,
                                u_updated_at = ?
                            WHERE
                                u_id = ?
                        """.formatted(tableName),
                entity.getUsername(),
                entity.getPassword(),
                entity.getNickname(),
                entity.getMobile(),
                entity.getIsAdmin(),
                ValueUtility.formatDateTime(entity.getCreatedAt()),
                ValueUtility.formatDateTime(entity.getUpdatedAt().orElse(null)),
                entity.getId()
        );
    }

    @Override
    public void deleteById(String id) {
        if (ValueUtility.isBlank(id)) {
            throw new PersistenceException("根据 Id 删除用户时必须提供 Id 参数");
        }
        databaseAdapter.getJdbcTemplate().update(
                "DELETE FROM %s WHERE u_id = ?".formatted(tableName), id
        );
    }

    @Override
    public Optional<User> findById(String id) {
        if (ValueUtility.isBlank(id)) {
            throw new PersistenceException("根据 Id 查找用户时必须提供 Id 参数");
        }
        // SqlRowSet sqlRowSet = databaseAdapter.getJdbcTemplate().queryForRowSet(
        //         "SELECT * FROM %s WHERE u_id = ?".formatted(tableName), id
        // );
        // if (sqlRowSet.next()) {
        //     return toEntity(sqlRowSet);
        // }
        // return null;
        List<User> list = databaseAdapter.getJdbcTemplate().query(
                "SELECT * FROM %s WHERE u_id = ?".formatted(tableName),
                (rs, rowNum) -> {
                    return toEntity(rs);
                },
                id
        );
        return Optional.ofNullable(DataAccessUtils.singleResult(list));
    }

    @Override
    public User findByIdOrThrow(String id) {
        return findById(id).orElseThrow(
                () -> new PersistenceException("无法找到 Id 为 %s 的用户".formatted(id))
        );
    }

    @Override
    public List<User> findByIds(List<String> ids) {
        if (ids == null || ids.isEmpty()) {
            return new ArrayList<>();
        }

        Map<String, Object> params = new HashMap<>();
        params.put("ids", ids);
        // SqlRowSet sqlRowSet = databaseAdapter.getNamedParameterJdbcTemplate().queryForRowSet(
        //         "SELECT * FROM %s WHERE u_id IN (:ids)".formatted(tableName), params
        // );
        // while (sqlRowSet.next()) {
        //     User entity = toEntity(sqlRowSet);
        //     list.add(entity);
        // }
        List<User> list = databaseAdapter.getNamedParameterJdbcTemplate().query(
                "SELECT * FROM %s WHERE u_id IN (:ids)".formatted(tableName), params,
                (rs, rowNum) -> {
                    return toEntity(rs);
                }
        );
        return list;
    }

    @Override
    public User findByUsername(String username) {
        if (ValueUtility.isBlank(username)) {
            throw new PersistenceException("查找用户时必须指定用户名");
        }
        // SqlRowSet sqlRowSet = databaseAdapter.getJdbcTemplate().queryForRowSet(
        //         "SELECT * FROM %s WHERE LOWER(u_username) = LOWER(?)".formatted(tableName), username
        // );
        // if (sqlRowSet.next()) {
        //     return toEntity(sqlRowSet);
        // }
        List<User> list = databaseAdapter.getJdbcTemplate().query(
                "SELECT * FROM %s WHERE LOWER(u_username) = LOWER(?)".formatted(tableName),
                (rs, rowNum) -> {
                    return toEntity(rs);
                },
                username
        );
        return DataAccessUtils.singleResult(list);
    }

    // =================================================================================================================

    @Override
    public boolean existsByUsername(String username) {
        if (ValueUtility.isBlank(username)) {
            throw new PersistenceException("无法检查用户名为空的用户是否存在");
        }
        Integer count = databaseAdapter.getJdbcTemplate().queryForObject(
                "SELECT COUNT(*) FROM %s WHERE LOWER(u_username) = LOWER(?)".formatted(tableName),
                Integer.class, username
        );
        return count == null || count == 0;
    }

    @Override
    public boolean existsByNickname(String nickname) {
        if (ValueUtility.isBlank(nickname)) {
            throw new PersistenceException("无法检查昵称为空的用户是否存在");
        }
        Integer count = databaseAdapter.getJdbcTemplate().queryForObject(
                "SELECT COUNT(*) FROM %s WHERE LOWER(u_nickname) = LOWER(?)".formatted(tableName),
                Integer.class, nickname
        );
        return count == null || count == 0;
    }

    @Override
    public boolean existsByMobile(String mobile) {
        if (ValueUtility.isBlank(mobile)) {
            throw new PersistenceException("无法检查手机号码为空的用户是否存在");
        }
        Integer count = databaseAdapter.getJdbcTemplate().queryForObject(
                "SELECT COUNT(*) FROM %s WHERE LOWER(u_mobile) = LOWER(?)".formatted(tableName),
                Integer.class, mobile
        );
        return count == null || count == 0;
    }

    // =================================================================================================================
    // UserQueryHandler

    // /**
    //  * 转换成 DTO
    //  */
    // private UserDto toDto(SqlRowSet sqlRowSet) {
    //     return new UserDto(
    //             sqlRowSet.getString("u_id"),
    //             sqlRowSet.getString("u_username"),
    //             // sqlRowSet.getString("u_password"),
    //             sqlRowSet.getString("u_nickname"),
    //             sqlRowSet.getString("u_mobile"),
    //             sqlRowSet.getBoolean("u_is_admin"),
    //             ValueUtility.toDateTimeOrNull(sqlRowSet.getString("u_created_at")),
    //             ValueUtility.toDateTimeOrNull(sqlRowSet.getString("u_updated_at"))
    //     );
    // }

    /**
     * 转换成 DTO
     */
    private UserDto toDto(ResultSet rs) {
        try {
            return new UserDto(
                    rs.getString("u_id"),
                    rs.getString("u_username"),
                    rs.getString("u_nickname"),
                    rs.getString("u_mobile"),
                    rs.getBoolean("u_is_admin"),
                    ValueUtility.toDateTimeOrNull(rs.getString("u_created_at")),
                    ValueUtility.toDateTimeOrNull(rs.getString("u_updated_at"))
            );
        } catch (Exception ex) {
            throw new PersistenceException("重建 UserDto 失败", ex);
        }
    }

    /**
     * 构造查询 SQL
     */
    private String buildQueryCriteriaSql(UserQueryCriteria criteria, Map<String, Object> params) {
        if (criteria == null) {
            return "";
        }
        List<String> sqls = new ArrayList<>();
        if (!ValueUtility.isBlank(criteria.getKeyword())) {
            sqls.add("(u_username LIKE :keyword ESCAPE '\\' OR u_nickname LIKE :keyword ESCAPE '\\')");
            params.put("keyword", databaseAdapter.escapeLikePattern(criteria.getKeyword()));
        }
        if (!sqls.isEmpty()) {
            return " WHERE " + String.join(" AND ", sqls);
        }
        return "";
    }

    private final static Map<String, String> SORT_FIELD_MAP = Map.of(
            UserQuerySortFields.CREATED_AT, "u_created_at",
            UserQuerySortFields.USERNAME, "u_username"
    );

    /**
     * 构造排序 SQL
     */
    private String buildQuerySortSql(LinkedHashMap<String, String> sortOptions) {
        List<String> sqls = new ArrayList<>();

        if (sortOptions != null) {
            sortOptions.forEach((key, value) -> {
                if (SORT_FIELD_MAP.containsKey(key)) {
                    sqls.add("%s %s".formatted(SORT_FIELD_MAP.get(key), value));
                }
            });
        }

        if (sqls.isEmpty()) {
            sqls.add("u_created_at DESC");
        }

        sqls.add("u_id DESC");
        return " ORDER BY " + String.join(", ", sqls);
    }

    @Override
    public Optional<UserDto> queryById(String id) {
        if (ValueUtility.isBlank(id)) {
            return Optional.empty();
        }
        // SqlRowSet sqlRowSet = databaseAdapter.getJdbcTemplate().queryForRowSet(
        //         "SELECT * FROM %s WHERE u_id = ?".formatted(tableName), id
        // );
        // if (sqlRowSet.next()) {
        //     return toDto(sqlRowSet);
        // }
        // return null;
        List<UserDto> list = databaseAdapter.getJdbcTemplate().query(
                "SELECT * FROM %s WHERE u_id = ?".formatted(tableName),
                (rs, rowNum) -> {
                    return toDto(rs);
                },
                id
        );
        return Optional.ofNullable(DataAccessUtils.singleResult(list));
    }

    @Override
    public UserDto queryByIdOrThrow(String id) {
        return queryById(id).orElseThrow(() -> new PersistenceException("用户 %s 不存在".formatted(id)));
    }

    @Override
    public int queryCount(UserQueryCriteria criteria) {
        Map<String, Object> params = new HashMap<>();
        String criteriaSql = buildQueryCriteriaSql(criteria, params);
        Integer count = databaseAdapter.getNamedParameterJdbcTemplate().queryForObject(
                "SELECT COUNT(*) FROM %s %s".formatted(tableName, criteriaSql), params, Integer.class
        );
        return count == null ? 0 : count;
    }

    @Override
    public List<UserDto> query(UserQueryCriteria criteria, LinkedHashMap<String, String> sortOptions) {
        Map<String, Object> params = new HashMap<>();
        String criteriaSql = buildQueryCriteriaSql(criteria, params);
        String sortSql = buildQuerySortSql(sortOptions);

        // SqlRowSet sqlRowSet = databaseAdapter.getNamedParameterJdbcTemplate().queryForRowSet(
        //         "SELECT * FROM %s %s %s".formatted(tableName, criteriaSql, sortSql), params
        // );
        // List<UserDto> list = new ArrayList<>();
        // while (sqlRowSet.next()) {
        //     list.add(toDto(sqlRowSet));
        // }
        // return list;
        List<UserDto> list = databaseAdapter.getNamedParameterJdbcTemplate().query(
                "SELECT * FROM %s %s %s".formatted(tableName, criteriaSql, sortSql), params,
                (rs, rowNum) -> {
                    return toDto(rs);
                }
        );
        return list;
    }

    @Override
    public List<UserDto> queryPage(
            int pageNum, int pageSize, UserQueryCriteria criteria, LinkedHashMap<String, String> sortOptions
    ) {
        Map<String, Object> params = new HashMap<>();
        String criteriaSql = buildQueryCriteriaSql(criteria, params);
        String sortSql = buildQuerySortSql(sortOptions);

        params.put("limitCount", pageSize);
        params.put("limitOffset", (pageNum - 1) * pageSize);

        // SqlRowSet sqlRowSet = databaseAdapter.getNamedParameterJdbcTemplate().queryForRowSet(
        //         "SELECT * FROM %s %s %s LIMIT :limitCount OFFSET :limitOffset"
        //                 .formatted(tableName, criteriaSql, sortSql), params
        // );
        // List<UserDto> list = new ArrayList<>();
        // while (sqlRowSet.next()) {
        //     list.add(toDto(sqlRowSet));
        // }
        // return list;

        List<UserDto> list = databaseAdapter.getNamedParameterJdbcTemplate().query(
                "SELECT * FROM %s %s %s LIMIT :limitCount OFFSET :limitOffset"
                        .formatted(tableName, criteriaSql, sortSql), params,
                (rs, rowNum) -> {
                    return toDto(rs);
                }
        );
        return list;
    }
}
