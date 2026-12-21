package com.example.backend.adapter.driving.user;

import com.example.backend.adapter.driving.ControllerException;
import com.example.backend.adapter.driving.RequestIdentityResolver;
import com.example.backend.adapter.driving.RequestValueResolver;
import com.example.backend.adapter.driving.Result;
import com.example.backend.application.user.UserManageService;
import com.example.backend.application.user.query.UserDto;
import com.example.backend.application.user.query.UserQueryCriteria;
import com.example.backend.application.user.query.UserQueryHandler;
import com.example.backend.utility.JsonExtractor;
import com.example.backend.utility.ValueUtility;
import jakarta.servlet.http.HttpServletRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.web.bind.annotation.RestController;

import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * 用户管理 Controller
 */
@RestController
public class UserManageController {

    private static final Logger logger = LoggerFactory.getLogger(UserManageController.class);

    private final RequestIdentityResolver requestIdentityResolver;
    private final UserQueryHandler userQueryHandler;
    private final UserManageService userManageService;

    public UserManageController(
            RequestIdentityResolver requestIdentityResolver,
            UserQueryHandler userQueryHandler,
            UserManageService userManageService
    ) {
        this.requestIdentityResolver = requestIdentityResolver;
        this.userQueryHandler = userQueryHandler;
        this.userManageService = userManageService;
    }

    /**
     * 用户列表
     */
    @RequestMapping(value = "/api/admin/user/list", method = RequestMethod.POST)
    public Result userList(@RequestBody String requestBody) {
        requestIdentityResolver.checkAdminPermission();

        JsonExtractor jsonExtractor = RequestValueResolver.buildJsonExtractor(requestBody);
        int pageNum = RequestValueResolver.normalizePageNum(jsonExtractor.getStringOrEmpty(List.of("pagination", "pageNum")));
        int pageSize = RequestValueResolver.normalizePageSize(jsonExtractor.getStringOrEmpty(List.of("pagination", "pageSize")));

        UserQueryCriteria criteria = new UserQueryCriteria();
        criteria.setKeyword(jsonExtractor.getStringOrEmpty(List.of("criteria", "keyword")));

        LinkedHashMap<String, Boolean> sortOptions = RequestValueResolver.getSortOptions(
                jsonExtractor.getNode("sort")
        );

        int totalCount = userQueryHandler.queryCount(criteria);
        RequestValueResolver.Pagination pagination = RequestValueResolver.normalizePagination(pageNum, pageSize, totalCount);
        List<UserDto> list = userQueryHandler.queryPage(pagination.pageNum(), pagination.pageSize(), criteria, sortOptions);
        return Result.okData(Map.of(
                "userList", list,
                "pagination", pagination
        ));
    }

    /**
     * 用户详情
     */
    @RequestMapping(value = "/api/admin/user/get", method = RequestMethod.GET)
    public Result userGet(HttpServletRequest request) {
        requestIdentityResolver.checkAdminPermission();

        String id = ValueUtility.emptyIfNull(request.getParameter("id"));
        UserDto user = userQueryHandler.queryById(id).orElseThrow(() -> new ControllerException("用户不存在"));
        return Result.okData(Map.of(
                "user", user
        ));
    }

    /**
     * 创建用户
     */
    @RequestMapping(value = "/api/admin/user/create", method = RequestMethod.POST)
    public Result userCreate(@RequestBody String requestBody) {
        requestIdentityResolver.checkAdminPermission();

        JsonExtractor jsonExtractor = RequestValueResolver.buildJsonExtractor(requestBody);
        String username = jsonExtractor.getStringOrEmpty("username");
        String password = jsonExtractor.getStringOrEmpty("password");
        String nickname = jsonExtractor.getStringOrEmpty("nickname");
        String mobile = jsonExtractor.getStringOrEmpty("mobile");
        boolean isAdmin = jsonExtractor.getBoolOrThrow("isAdmin", "是否管理员值无效");

        String userId = userManageService.createUser(username, password, nickname, mobile, isAdmin);
        return Result.okData(Map.of(
                "id", userId
        ));
    }

    /**
     * 修改用户
     */
    @RequestMapping(value = "/api/admin/user/update", method = RequestMethod.POST)
    public Result userUpdate(@RequestBody String requestBody) {
        requestIdentityResolver.checkAdminPermission();

        JsonExtractor jsonExtractor = RequestValueResolver.buildJsonExtractor(requestBody);
        String id = jsonExtractor.getStringOrEmpty("id");
        String username = jsonExtractor.getStringOrEmpty("username");
        String nickname = jsonExtractor.getStringOrEmpty("nickname");
        String mobile = jsonExtractor.getStringOrEmpty("mobile");
        boolean isAdmin = jsonExtractor.getBoolOrThrow("isAdmin", "是否管理员值无效");

        userManageService.updateUser(id, username, nickname, mobile, isAdmin);
        return Result.ok();
    }

    /**
     * 删除用户
     */
    @RequestMapping(value = "/api/admin/user/delete", method = RequestMethod.POST)
    public Result userDelete(@RequestBody String requestBody) {
        requestIdentityResolver.checkAdminPermission();

        JsonExtractor jsonExtractor = RequestValueResolver.buildJsonExtractor(requestBody);
        String id = jsonExtractor.getNotBlankStringOrThrow("id", "用户 Id 不能为空");

        userManageService.deleteUser(id);
        return Result.ok();
    }
}
