using System.Security.Claims;
using A4_EF_CRUD_Validation.Models;
using Microsoft.AspNetCore.Authentication;
using Microsoft.AspNetCore.Authentication.Cookies;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;

namespace A4_EF_CRUD_Validation.Controllers;

public class AuthController(CourseDbContext db) : Controller
{
    [AllowAnonymous]
    [HttpGet]
    public IActionResult Login(string? returnUrl = null)
    {
        ViewData["ReturnUrl"] = returnUrl;
        return View(new UserViewModel());
    }

    [AllowAnonymous]
    [HttpGet]
    public IActionResult Denied()
    {
        return View();
    }

    [AllowAnonymous]
    [HttpPost]
    [ActionName("Denied")]
    public IActionResult DeniedPost()
    {
        return RedirectToAction("Show", "Course");
    }

    [HttpPost]
    public async Task<IActionResult> Login(UserViewModel uvm, string? returnUrl = null)
    {
        // Find the user
        User? user = db.Users.FirstOrDefault(u => u.UserName == uvm.Username);
        // when the user is not found return
        if (user == null)
        {
            ModelState.AddModelError("", "Incorrect Username or Password");
            return View(uvm);
        }

        // Make sure the password is correct
        PasswordHasher<User> passHasher = new();
        if (
            passHasher.VerifyHashedPassword(user, user.PasswordHash, uvm.Password)
            == PasswordVerificationResult.Failed
        )
        {
            ModelState.AddModelError("", "Incorrect Username or Password");
            return View(uvm);
        }

        // Claims
        // CS RECOMMENDS THIS NEW SYNTAX
        List<Claim> claims =
        [
            new Claim(ClaimTypes.Name, user.UserName),
            new Claim("IsAdmin", user.IsAdmin ? "true" : "false"),
        ];

        ClaimsIdentity ci = new(claims, CookieAuthenticationDefaults.AuthenticationScheme);
        ClaimsPrincipal p = new(ci);

        await HttpContext.SignInAsync(p);
        // Handle the return url stuff so they can go where they intended after
        if (!string.IsNullOrEmpty(returnUrl) && Url.IsLocalUrl(returnUrl))
        {
            return LocalRedirect(returnUrl);
        }
        return RedirectToAction("Index", "Home");
    }

    [HttpPost]
    public async Task<IActionResult> Logout()
    {
        await HttpContext.SignOutAsync();
        return RedirectToAction("Index", "Home");
    }
}
