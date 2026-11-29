using A4_EF_CRUD_Validation.Models;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace A4_EF_CRUD_Validation.Controllers;

public class CourseController(CourseDbContext service) : Controller
{
    [AllowAnonymous]
    public IActionResult Index()
    {
        return RedirectToAction("Show", "Course");
    }

    [Authorize]
    public IActionResult Show()
    {
        List<Course> items = service.Course.OrderBy(m => m.Id).ToList();
        return View(items);
    }

    [HttpGet]
    [Authorize]
    public IActionResult Create()
    {
        if (!User.HasClaim("IsAdmin", "true"))
        {
            return Forbid();
        }
        Course c = new();
        return View(c);
    }

    [HttpPost, ActionName("Create")]
    [Authorize]
    public IActionResult CreatePost(Course c)
    {
        if (!User.HasClaim("IsAdmin", "true"))
        {
            return Forbid();
        }
        if (!ModelState.IsValid)
        {
            return View(c);
        }
        service.Add(c);
        service.SaveChanges();
        return RedirectToAction(nameof(Index));
    }

    [HttpGet]
    [Authorize]
    public IActionResult Edit(int id)
    {
        if (!User.HasClaim("IsAdmin", "true"))
        {
            return Forbid();
        }
        Course? foundCourse = service.Course.FirstOrDefault(c => c.Id == id);
        if (foundCourse == null)
        {
            return NotFound();
        }
        return View(foundCourse);
    }

    [HttpPost, ActionName("Edit")]
    [Authorize]
    public IActionResult EditPost(Course updatedCourse)
    {
        if (!User.HasClaim("IsAdmin", "true"))
        {
            return Forbid();
        }
        // Make sure the model is valid
        if (!ModelState.IsValid)
        {
            return View(updatedCourse);
        }
        Course? foundCourse = service.Course.Find(updatedCourse.Id);
        // Make sure we found one
        if (foundCourse == null)
        {
            return NotFound();
        }
        // Update
        foundCourse.Instructor = updatedCourse.Instructor;
        foundCourse.Title = updatedCourse.Title;
        foundCourse.Credits = updatedCourse.Credits;
        foundCourse.Online = updatedCourse.Online;
        // Save
        service.SaveChanges();
        return RedirectToAction(nameof(Index));
    }

    [Authorize]
    [HttpGet]
    public IActionResult Delete(int id)
    {
        if (!User.HasClaim("IsAdmin", "true"))
        {
            return Forbid();
        }
        Course? foundCourse = service.Course.FirstOrDefault(c => c.Id == id);
        if (foundCourse == null)
        {
            return NotFound();
        }
        return View(foundCourse);
    }

    [HttpPost, ActionName("Delete")]
    [Authorize]
    public IActionResult DeletePost(int id)
    {
        Course? foundCourse = service.Course.Find(id);
        if (foundCourse == null)
        {
            return NotFound();
        }
        service.Course.Remove(foundCourse);
        service.SaveChanges();

        return RedirectToAction(nameof(Index));
    }
}
