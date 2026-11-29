from django.contrib import messages
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from .models import Course
from django.contrib.auth import authenticate, login, logout


def home(request):
    all_courses = Course.objects.all()
    return render(request, 'portal/home.html', {'courses': all_courses})


def courses(request):
    all_courses = Course.objects.all()
    return render(request, 'portal/courses.html', {'courses': all_courses})


def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    return render(request, 'portal/course_detail.html', {'course': course})

def signup(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm = request.POST.get('confirm_password', '')

        if not name or not email or not password or not confirm:
            messages.error(request, 'All fields are required.')
        elif password != confirm:
            messages.error(request, 'Passwords do not match.')
        elif len(password) < 8:
            messages.error(request, 'Password must be at least 8 characters.')
        elif User.objects.filter(username=email).exists():
            messages.error(request, 'An account with this email already exists.')
        else:
            User.objects.create_user(
                username=email, email=email, password=password, first_name=name
            )
            messages.success(request, 'Account created. Please log in.')
            return redirect('login')

    return render(request, 'portal/signup.html')


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')

        if not email or not password:
            messages.error(request, 'Email and password are required.')
        else:
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            messages.error(request, 'Invalid email or password.')

    return render(request, 'portal/login.html')

def logout_view(request):
    logout(request)
    return redirect('home')