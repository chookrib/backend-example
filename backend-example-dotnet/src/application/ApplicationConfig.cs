using src.utility;

namespace src.application
{
    /// <summary>
    /// Application Config
    /// </summary>
    public class ApplicationConfig
    {
        private readonly string appName;
        private readonly string appEnv;
        //private readonly IServiceProvider serviceProvider;

        public ApplicationConfig(
            IConfiguration configuration
            // , IServiceProvider serviceProvider
            )
        {
            this.appName = ValueUtility.RequireNotBlank(configuration.GetValue<string>("App:Name"), "未配置 App:Name");
            this.appEnv = ValueUtility.RequireNotBlank(configuration.GetValue<string>("App:Env"), "未配置 App:Env");
            //this.serviceProvider = serviceProvider;
        }

        /// <summary>
        /// 应用名称
        /// </summary>
        public string GetAppName()
        {
            return appName;
        }

        /// <summary>
        /// 应用运行环境
        /// </summary>
        public string GetAppEnv()
        {
            return appEnv;
        }

        /// <summary>
        /// 应用运行环境是否是开发环境
        /// </summary>
        /// <returns></returns>
        public bool IsAppEnvDev()
        {
            return appEnv.ToLower() == "dev";
            //configuration.GetValue<string>("ASPNETCORE_ENVIRONMENT") == "Development";
            //Environment.GetEnvironmentVariable("ASPNETCORE_ENVIRONMENT") == "Development";
        }

        ///// <summary>
        ///// 从容器中获取实例
        ///// </summary>
        //public T GetService<T>()
        //{
        //    if (serviceProvider == null)
        //        throw new Exception($"没有提供 IServiceProvider");
        //    T? t = serviceProvider.GetService<T>();
        //    if (t == null)
        //        throw new Exception($"IServiceProvider 中没有注册 {typeof(T)}");
        //    return t;
        //}
    }
}
