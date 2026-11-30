using src.domain.user;
using src.utility;

namespace src.application.user
{
    /// <summary>
    /// 用户认证 Service
    /// </summary>
    public class UserAuthService
    {
        private readonly UserRepository userRepository;
        private readonly string accessTokenJwtSecret;
        private readonly int accessTokenTtlMinute;

        public UserAuthService(IConfiguration configuration, UserRepository userRepository)
        {
            this.accessTokenJwtSecret = ValueUtility.RequireNotBlank(configuration.GetValue<string>("App:AccessToJwtSecret"), "未配置 App:AccessToJwtSecret");
            if(this.accessTokenJwtSecret.Length < 32)
                throw new ApplicationException("App:AccessToJwtSecret 配置长度不能少于 32");
            try
            {
                this.accessTokenTtlMinute = ValueUtility.TtlToMinute(configuration.GetValue<string>("App:JwtTtl", string.Empty));
            }
            catch
            {
                throw new ApplicationException("App:JwtTtl 配置错误");
            }
            this.userRepository = userRepository;
        }

        /// <summary>
        /// 登录，返回 AccessToken
        /// </summary>
        public async Task<string> Login(string username, string password)
        {
            User? user = await userRepository.FindByUsername(username);
            if (user == null || !user.IsPasswordMatch(password))
                throw new ApplicationException("密码错误");
            return CryptoUtility.JwtEncode(new Dictionary<string, object>()
            {
                { "id", user.Id }
            }, accessTokenJwtSecret, DateTime.Now.AddMinutes(accessTokenTtlMinute));
        }

        /// <summary>
        /// 根据 AccessToken 获取登录用户 Id
        /// </summary>
        public string GetLoginUserId(string accessToken)
        {
            if (ValueUtility.IsBlank(accessToken))
            {
                return string.Empty;
            }

            try
            {
                IDictionary<string, object> payload = CryptoUtility.JwtDecode(accessToken, accessTokenJwtSecret);
                //return payload["id"];
                if (payload.TryGetValue("id", out object? id) && id != null)
                    return id.ToString()!;
                return string.Empty;
            }
            catch
            {
                return string.Empty;
            }
        }

    }
}
