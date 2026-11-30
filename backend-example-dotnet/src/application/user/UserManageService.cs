using src.application.sys.@lock;
using src.domain.user;
using src.utility;

namespace src.application.user
{
    /// <summary>
    /// 用户管理 Service
    /// </summary>
    public class UserManageService
    {
        private readonly UserRepository userRepository;
        private readonly UserUniquenessValidator userUniqueSpecification;
        private readonly LockService lockService;

        public UserManageService(
            UserRepository userRepository,
            UserUniquenessValidator userUniqueSpecification,
            LockService lockService)
        {
            this.userRepository = userRepository;
            this.userUniqueSpecification = userUniqueSpecification;
            this.lockService = lockService;
        }

        /// <summary>
        /// 设置用户管理员状态
        /// </summary>
        public async Task SetAdmin(string id, bool isAdmin)
        {
            User user = await userRepository.FindByIdOrThrow(id);
            user.SetAdmin(isAdmin);
            await userRepository.Update(user);
        }

        /// <summary>
        /// 创建用户
        /// </summary>
        public async Task<string> CreateUser(string username, string password, string nickname, string mobile, bool isAdmin)
        {
            await using(await lockService.LockAsync(LockKeyConstants.USER))
            {
                User user = await User.Create(IdentifierUtility.GenerateUUIDv7(), username, password, nickname, mobile, isAdmin,
                    userUniqueSpecification);
                await userRepository.Insert(user);
                return user.Id;
            }
        }

        /// <summary>
        /// 修改用户
        /// </summary>
        public async Task UpdateUser(string id, string username, string nickname, string mobile, bool isAdmin)
        {
            await using (await lockService.LockAsync(LockKeyConstants.USER))
            {
                User user = await userRepository.FindByIdOrThrow(id);
                await user.Update(username, nickname, mobile, isAdmin, userUniqueSpecification);
                await userRepository.Update(user);
            }
        }

        /// <summary>
        /// 删除用户
        /// </summary>
        public async Task DeleteUser(string id)
        {
            await userRepository.DeleteById(id);
        }
    }
}
