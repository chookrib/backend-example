using System.Collections.Concurrent;

using log4net;

namespace src.application.sys.@lock
{
    /// <summary>
    /// 基于 SemaphoreSlim 实现的锁 Service
    /// </summary>
    public class SemaphoreLockService : LockService
    {
        private static readonly ILog logger = LogManager.GetLogger(typeof(SemaphoreLockService));

        private readonly bool logEnabled;
        private readonly ConcurrentDictionary<string, SemaphoreSlim> locks = new();

        public SemaphoreLockService(ApplicationConfig applicationConfig)
        {
            this.logEnabled = applicationConfig.IsAppEnvDev();
        }

        public IDisposable Lock(string key, int timeout = 10)
        {
            SemaphoreSlim semaphore = locks.GetOrAdd(key, _ => new SemaphoreSlim(1, 1));
            bool acquired = semaphore.Wait(TimeSpan.FromSeconds(timeout));
            if (!acquired)
            {
                throw new LockException(
                        $"线程 {Environment.CurrentManagedThreadId} 获取 Semaphore 同步锁 {key} 失败"
                        );
            }
            if (logEnabled)
            {
                logger.Info($"线程 {Environment.CurrentManagedThreadId} 获取 Semaphore 同步锁 {key} 成功");
            }
            return new SemaphoreLockHandler(logEnabled, semaphore, key);
        }

        public async ValueTask<IAsyncDisposable> LockAsync(string key, int timeout = 10)
        {
            SemaphoreSlim semaphore = locks.GetOrAdd(key, _ => new SemaphoreSlim(1, 1));
            bool acquired = await semaphore.WaitAsync(TimeSpan.FromSeconds(timeout));
            if (!acquired)
            {
                throw new LockException(
                        $"线程 {Environment.CurrentManagedThreadId} 获取 Semaphore 同步锁 {key} 失败"
                        );
            }
            if (logEnabled)
            {
                logger.Info($"线程 {Environment.CurrentManagedThreadId} 获取 Semaphore 异步锁 {key} 成功");
            }
            return new AsyncSemaphoreLockHandler(logEnabled, semaphore, key);
        }

        /// <summary>
        /// Semaphore 同步锁处理器
        /// </summary>
        public sealed class SemaphoreLockHandler : IDisposable
        {
            private readonly bool logEnabled;
            private readonly SemaphoreSlim semaphore;
            private readonly string key;
            bool isDisposed = false;

            public SemaphoreLockHandler(bool logEnabled, SemaphoreSlim semaphore, string key)
            {
                this.logEnabled = logEnabled;
                this.semaphore = semaphore;
                this.key = key;
            }

            public void Dispose()
            {
                if (!isDisposed)
                {
                    semaphore.Release();
                    isDisposed = true;
                    if (logEnabled)
                    {
                        logger.Info($"线程 {Environment.CurrentManagedThreadId} 释放 Semaphore 同步锁 {key} 成功");
                    }
                }
            }
        }

        /// <summary>
        /// Semaphore 异步锁处理器
        /// </summary>
        public sealed class AsyncSemaphoreLockHandler : IAsyncDisposable
        {
            private readonly bool logEnabled;
            private readonly SemaphoreSlim semaphore;
            private readonly string key;
            bool isDisposed = false;

            public AsyncSemaphoreLockHandler(bool logEnabled, SemaphoreSlim semaphore, string key)
            {
                this.logEnabled = logEnabled;
                this.semaphore = semaphore;
                this.key = key;
            }

            public ValueTask DisposeAsync()
            {
                if (!isDisposed)
                {
                    semaphore.Release();
                    isDisposed = true;
                    if (logEnabled)
                    {
                        logger.Info($"线程 {Environment.CurrentManagedThreadId} 释放 Semaphore 同步锁 {key} 成功");
                    }
                }
                return default;
            }
        }
    }
}

