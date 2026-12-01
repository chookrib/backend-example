using System.Text.Json.Nodes;

namespace src.utility
{
    /// <summary>
    /// JSON Extractor
    /// </summary>
    public class JsonExtractor
    {
        private readonly JsonNode rootNode;

        public JsonExtractor(string jsonString)
        {
            this.rootNode = JsonUtility.Deserialize(jsonString);
        }

        /// <summary>
        /// 获取节点，失败返回 null
        /// </summary>
        public JsonNode? GetNode(string name)
        {
            if (ValueUtility.IsBlank(name))
            {
                return null;
            }
            if (rootNode is not JsonObject obj)
            {
                return null;
            }
            if (!obj.ContainsKey(name))
            {
                return null;
            }
            return rootNode[name];

        }

        /// <summary>
        /// 获取节点，失败抛出指定消息异常
        /// </summary>

        public JsonNode GetNodeOrThrow(string name, string? message = null)
        {
            JsonNode? node = GetNode(name);
            if (node == null)
            {
                throw new UtilityException(ValueUtility.IsBlank(message) ? $"JSON 中 {name} 不存在" : message!);
            }
            return node;
        }


        /// <summary>
        /// 获取节点，失败返回 null
        /// </summary>
        public JsonNode? GetNode(IList<string> names)
        {
            if (names == null || names.Count == 0)
            {
                return null;
            }

            JsonNode node = rootNode;
            foreach (string name in names)
            {
                if (node is not JsonObject obj)
                {
                    return null;
                }
                if (!obj.ContainsKey(name))
                {
                    return null;
                }
                JsonNode? n = node[name];
                if (n == null)
                {
                    return null;
                }
                node = n;
            }
            return node;
        }

        /// <summary>
        /// 获取节点，失败抛出指定消息异常
        /// </summary>

        public JsonNode GetNodeOrThrow(IList<string> names, string? message = null)
        {
            JsonNode? node = GetNode(names);
            if (node == null)
            {
                throw new UtilityException(ValueUtility.IsBlank(message) ? $"JSON 中 {string.Join(".", names)} 不存在" : message!);
            }
            return node;
        }

        // =================================================================================================================

        /// <summary>
        /// 获取字符串值，失败返回 null
        /// </summary>
        public string? GetStringOrNull(string name)
        {
            JsonNode? node = GetNode(name);
            if (node == null)
            {
                return null;
            }
            if (node is JsonValue value)
            {
                //if (value.TryGetValue<string>(out string? result) && result != null)
                //    return result;
                //return null;
                return value.ToString();
            }
            return node.ToJsonString();
        }

        /// <summary>
        /// 获取字符串值，失败返回空字符串
        /// </summary>
        public string GetStringOrEmpty(string name)
        {
            return ValueUtility.EmptyIfNull(GetStringOrNull(name));
        }

        /// <summary>
        /// 获取字符串值，如果为空字符串抛出指定消息异常
        /// </summary>
        public string GetNotBlankStringOrThrow(string name, string? message = null)
        {
            string? value = GetStringOrEmpty(name);
            if (ValueUtility.IsBlank(value))
            {
                throw new UtilityException(ValueUtility.IsBlank(message) ? $"JSON 中 {name} 为空字符串" : message!);
            }
            return value!;
        }

        /// <summary>
        /// 获取字符串值，失败返回 null
        /// </summary>
        public string? GetStringOrNull(IList<string> names)
        {
            JsonNode? node = GetNode(names);
            if (node == null)
            {
                return null;
            }
            if (node is JsonValue value)
            {
                //if (value.TryGetValue<string>(out string? result) && result != null)
                //    return result;
                //return null;
                return value.ToString();
            }
            return node.ToJsonString();
        }

        /// <summary>
        /// 获取字符串值，失败返回空字符串
        /// </summary>
        public string GetStringOrEmpty(IList<string> names)
        {
            return ValueUtility.EmptyIfNull(GetStringOrNull(names));
        }

        /// <summary>
        /// 获取字符串值，如果为空字符串抛出指定消息异常
        /// </summary>
        public string GetNotBlankStringOrThrow(IList<string> names, string? message = null)
        {
            string? value = GetStringOrEmpty(names);
            if (ValueUtility.IsBlank(value))
            {
                throw new UtilityException(ValueUtility.IsBlank(message) ? $"JSON 中 {string.Join(".", names)} 为空字符串" : message!);
            }
            return value!;
        }

        // =================================================================================================================

        /// <summary>
        /// 获取字符串列表
        /// </summary>
        public IList<string> GetStringList(string name)
        {
            IList<string> ss = new List<string>();
            JsonNode? node = GetNode(name);
            if (node != null && node is JsonArray a)
            {
                foreach (JsonNode? n in a)
                {
                    //if (n != null && n is JsonValue v && v.TryGetValue<string>(out string? s))
                    //{
                    //    ss.Add(s?.Trim() ?? string.Empty);
                    //}
                    if (n != null)
                    {
                        ss.Add(n.ToString());
                    }
                }
            }
            return ss;
        }

        /// <summary>
        /// 获取字符串列表
        /// </summary>
        public IList<string> GetStringList(IList<string> names)
        {
            IList<string> ss = new List<string>();
            JsonNode? node = GetNode(names);
            if (node != null && node is JsonArray a)
            {
                foreach (JsonNode? n in a)
                {
                    //if (n != null && n is JsonValue v && v.TryGetValue<string>(out string? s))
                    //{
                    //    ss.Add(s?.Trim() ?? string.Empty);
                    //}
                    if (n != null)
                    {
                        ss.Add(n.ToString());
                    }
                }
            }
            return ss;

        }

        // =================================================================================================================

        public bool? GetBoolOrNull(string name)
        {
            return ValueUtility.ToBoolOrNull(GetStringOrEmpty(name));
        }

        public bool GetBoolOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToBoolOrThrow(GetStringOrEmpty(name), message);
        }

        public bool? GetBoolAllowBlankOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToBoolAllowBlankOrThrow(GetStringOrEmpty(name), message);
        }

        public bool? GetBoolOrNull(IList<string> names)
        {
            return ValueUtility.ToBoolOrNull(GetStringOrEmpty(names));
        }

        public bool GetBoolOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToBoolOrThrow(GetStringOrEmpty(names), message);
        }

        public bool? GetBoolAllowBlankOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToBoolAllowBlankOrThrow(GetStringOrEmpty(names), message);
        }

        // =================================================================================================================

        public int? GetIntOrNull(string name)
        {
            return ValueUtility.ToIntOrNull(GetStringOrEmpty(name));
        }

        public int GetIntOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToIntOrThrow(GetStringOrEmpty(name), message);
        }

        public int? GetIntAllowBlankOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToIntAllowBlankOrThrow(GetStringOrEmpty(name), message);
        }

        public int? GetIntOrNull(IList<string> names)
        {
            return ValueUtility.ToIntOrNull(GetStringOrEmpty(names));
        }

        public int GetIntOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToIntOrThrow(GetStringOrEmpty(names), message);
        }

        public int? GetIntAllowBlankOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToIntAllowBlankOrThrow(GetStringOrEmpty(names), message);
        }

        // =================================================================================================================

        public long? GetLongOrNull(string name)
        {
            return ValueUtility.ToLongOrNull(GetStringOrEmpty(name));
        }

        public long GetLongOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToLongOrThrow(GetStringOrEmpty(name), message);
        }

        public long? GetLongAllowBlankOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToLongAllowBlankOrThrow(GetStringOrEmpty(name), message);
        }

        public long? GetLongOrNull(IList<string> names)
        {
            return ValueUtility.ToLongOrNull(GetStringOrEmpty(names));
        }

        public long GetLongOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToLongOrThrow(GetStringOrEmpty(names), message);
        }

        public long? GetLongAllowBlankOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToLongAllowBlankOrThrow(GetStringOrEmpty(names), message);
        }

        // =================================================================================================================

        public decimal? GetDecimalOrNull(string name)
        {
            return ValueUtility.ToDecimalOrNull(GetStringOrEmpty(name));
        }

        public decimal GetDecimalOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToDecimalOrThrow(GetStringOrEmpty(name), message);
        }

        public decimal? GetDecimalAllowBlankOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToDecimalAllowBlankOrThrow(GetStringOrEmpty(name), message);
        }

        public decimal? GetDecimalOrNull(IList<string> names)
        {
            return ValueUtility.ToDecimalOrNull(GetStringOrEmpty(names));
        }

        public decimal GetDecimalOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToDecimalOrThrow(GetStringOrEmpty(names), message);
        }

        public decimal? GetDecimalAllowBlankOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToDecimalAllowBlankOrThrow(GetStringOrEmpty(names), message);
        }

        // =================================================================================================================

        public DateTime? GetDateTimeOrNull(string name)
        {
            return ValueUtility.ToDateTimeOrNull(GetStringOrEmpty(name));
        }

        public DateTime GetDateTimeOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToDateTimeOrThrow(GetStringOrEmpty(name), message);
        }

        public DateTime? GetDateTimeAllowBlankOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToDateTimeAllowBlankOrThrow(GetStringOrEmpty(name), message);
        }

        public DateTime? GetDateTimeOrNull(IList<string> names)
        {
            return ValueUtility.ToDateTimeOrNull(GetStringOrEmpty(names));
        }

        public DateTime GetDateTimeOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToDateTimeOrThrow(GetStringOrEmpty(names), message);
        }

        public DateTime? GetDateTimeAllowBlankOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToDateTimeAllowBlankOrThrow(GetStringOrEmpty(names), message);
        }


        // =================================================================================================================

        public DateOnly? GetDateOrNull(string name)
        {
            return ValueUtility.ToDateOrNull(GetStringOrEmpty(name));
        }

        public DateOnly GetDateOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToDateOrThrow(GetStringOrEmpty(name), message);
        }

        public DateOnly? GetDateAllowBlankOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToDateAllowBlankOrThrow(GetStringOrEmpty(name), message);
        }

        public DateOnly? GetDateOrNull(IList<string> names)
        {
            return ValueUtility.ToDateOrNull(GetStringOrEmpty(names));
        }

        public DateOnly GetDateOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToDateOrThrow(GetStringOrEmpty(names), message);
        }

        public DateOnly? GetDateAllowBlankOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToDateAllowBlankOrThrow(GetStringOrEmpty(names), message);
        }

        // =================================================================================================================

        public TimeOnly? GetTimeOrNull(string name)
        {
            return ValueUtility.ToTimeOrNull(GetStringOrEmpty(name));
        }

        public TimeOnly GetTimeOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToTimeOrThrow(GetStringOrEmpty(name), message);
        }

        public TimeOnly? GetTimeAllowBlankOrThrow(string name, string? message = null)
        {
            return ValueUtility.ToTimeAllowBlankOrThrow(GetStringOrEmpty(name), message);
        }

        public TimeOnly? GetTimeOrNull(IList<string> names)
        {
            return ValueUtility.ToTimeOrNull(GetStringOrEmpty(names));
        }

        public TimeOnly GetTimeOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToTimeOrThrow(GetStringOrEmpty(names), message);
        }

        public TimeOnly? GetTimeAllowBlankOrThrow(IList<string> names, string? message = null)
        {
            return ValueUtility.ToTimeAllowBlankOrThrow(GetStringOrEmpty(names), message);
        }

    }
}
