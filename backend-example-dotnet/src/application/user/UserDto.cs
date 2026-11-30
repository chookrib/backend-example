using src.utility;

namespace src.application.user
{
    /// <summary>
    /// 用户 DTO
    /// </summary>
    public class UserDto
    {
        public string Id { get; private set; }

        public string Username { get; private set; }

        //public string Password { get; private set; }

        public string Nickname { get; private set; }

        public string Mobile { get; private set; }

        public bool IsAdmin { get; private set; }

        public DateTime CreatedAt { get; private set; }

        public DateTime? UpdatedAt { get; private set; }

        public UserDto(string id, string username, string nickname, string mobile, bool isAdmin, DateTime createdAt, DateTime? updatedAt)
        {
            Id = ValueUtility.RequireNotBlank(id);
            Username = ValueUtility.EmptyIfNull(username);
            Nickname = ValueUtility.EmptyIfNull(nickname);
            Mobile = ValueUtility.EmptyIfNull(mobile);
            IsAdmin = isAdmin;
            CreatedAt = createdAt;
            UpdatedAt = updatedAt;
        }
    }
}
