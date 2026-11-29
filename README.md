# My Canvas - Django Learning Portal

**Student:** <Mayank Barak>
**Roll Number:** <2502140042>
**Section:** <Cs Ds>

## Project Objective
A multi-page Django website that shows how to structure a site with templates,
URL routing, views, static files, a database model, and basic authentication.

## Website Theme / Reference
A university learning portal (inspired by the layout of a Canvas-style LMS).
All branding, text, and styling are my own and the site is not official.

## Features and Page Descriptions

| Page | URL | Description |
|---|---|---|
| Home | `/` | Hero banner, course work counts, course grades from the database, announcements, to-do, people, progress overview |
| Courses (content page A) | `/courses/` | Course cards loaded from the database |
| Course Detail (content page B) | `/courses/<id>/` | Overview table and course sections for the selected course |
| Sign Up | `/signup/` | Name, email, password, confirm password |
| Login | `/login/` | Email and password |
| Logout | `/logout/` | Ends the session and returns Home |
| Admin | `/admin/` | Add and edit courses |

- Shared header and footer on the main pages through `base.html`
- Sign Up checks required fields, matching passwords, a minimum length of 8, and duplicate emails
- Passwords are hashed by Django's built-in `User` model
- Success and error messages after form submission
- Forms use POST and include `{% csrf_token %}`
- Header changes between Login/Sign Up and the user's name/Logout
- Responsive layout for small screens

## Navigation Flow
- Home -> Courses (tab, header, hero button) -> Course Detail (click a course name)
- Home -> Course Detail (click a course in Course grades)
- Header -> Login <-> Sign Up (each links to the other)
- Login and Sign Up -> Back to Home
- Logo or Home link on every page -> Home

## Technologies Used
- Python 3 and Django 5.2
- SQLite database
- HTML, CSS, and a small amount of JavaScript

## Django Project Structure
```
canvas_clone/
├── manage.py
├── canvas_clone/        # project settings and root urls
└── portal/              # app
    ├── models.py        # Course model
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── fixtures/courses.json
    ├── migrations/
    ├── templates/portal/
    └── static/portal/css/style.css
```

## How to Run the Project
1. Install Django: `python3 -m pip install django`
2. Open a terminal in the folder that contains `manage.py`
3. Create the database tables: `python3 manage.py migrate`
4. Load the sample courses: `python3 manage.py loaddata courses`
5. (Optional) Create an admin account: `python3 manage.py createsuperuser`
6. Start the server: `python3 manage.py runserver`
7. Open `http://127.0.0.1:8000/`

Set `DJANGO_SECRET_KEY` as an environment variable for any real deployment.
`DEBUG` is `True` for development only.

## Publish the source on GitHub
This folder is ready to be pushed as a GitHub repository. GitHub Pages cannot
host this project because Django needs a Python server and a database. To put
the source code on GitHub after creating an empty repository there, run:

```bash
git remote add origin https://github.com/YOUR-USERNAME/canvas-clone.git
git branch -M main
git push -u origin main
```

For a live deployment, use a Python host such as Render, Railway, or
PythonAnywhere, then set a strong `DJANGO_SECRET_KEY`, turn `DEBUG` off, and
configure the host name in `ALLOWED_HOSTS`.

## Screenshots
(Add: Home, Courses, Course Detail, Sign Up, Login)

## Known Limitations / Future Improvements
- Dashboard cards (course work counts, announcements, to-do, people, progress) are static demo content, not stored in the database
- Course Detail sections (About, Objectives, Weekly Plan, Assessment) use the same sample text for every course
- The sidebar avatar is a fixed placeholder
- No password reset, email verification, or per-user course enrolment
- Future: store assignments and announcements as models and show each student only their own courses
