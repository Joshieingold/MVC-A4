using A4_EF_CRUD_Validation.Models;
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;

var builder = WebApplication.CreateBuilder(args);

// Add services to the container.
builder.Services.AddControllersWithViews();
builder.Services.AddDbContext<CourseDbContext>(options =>
    options.UseSqlite(builder.Configuration.GetConnectionString("CourseDb"))
);
builder
    .Services.AddAuthentication("app-cookie")
    .AddCookie(
        "app-cookie",
        option =>
        {
            option.LoginPath = "/Auth/Login";
            option.AccessDeniedPath = "/Auth/Denied";
        }
    );

var app = builder.Build();

// Configure the HTTP request pipeline.
if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Home/Error");
    // The default HSTS value is 30 days. You may want to change this for production scenarios, see https://aka.ms/aspnetcore-hsts.
    app.UseHsts();
}

app.UseHttpsRedirection();
app.UseRouting();

// NEEDS TO BE THIS ORDER
app.UseAuthentication();
app.UseAuthorization();

app.MapStaticAssets();

app.MapControllerRoute(name: "default", pattern: "{controller=Home}/{action=Index}/{id?}")
    .WithStaticAssets();

// var hasher = new PasswordHasher<User>();
// var hash = hasher.HashPassword(new User(), "123");
// Console.WriteLine(hash);
app.Run();
