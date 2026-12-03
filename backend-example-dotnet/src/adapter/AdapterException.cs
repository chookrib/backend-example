namespace src.adapter
{
    /// <summary>
    /// Adapter Exception
    /// </summary>
    public class AdapterException : Exception
    {
        public AdapterException() { }

        public AdapterException(string message) : base(message) { }

        public AdapterException(string message, Exception innerException)
            : base(message, innerException) { }
    }
}
