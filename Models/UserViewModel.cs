namespace A4_EF_CRUD_Validation.Models;

using System.ComponentModel.DataAnnotations;

public class UserViewModel
{
    [Required(ErrorMessage = "Please enter your username")]
    public string? Username { get; set; }

    [Required(ErrorMessage = "Please enter your password")]
    public string? Password { get; set; }
}
