# My Canvas - Django Learning Portal

**Student:** Mayank Barak
**Roll Number:** 2502140042
**Section:** Cs Ds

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

## Screenshots and Demo

### Home
![Home page](screenshots/home.png)

### Courses
![Courses page](screenshots/cources.png)

### Course detail
![Course detail page](screenshots/course_detail.png)

### Login
![Login page](screenshots/login.png)

### Sign Up
![Sign Up page](screenshots/signup.png)

[Watch the screen recording demo](screen-recordings/canvas-clone%20demo.mov)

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

