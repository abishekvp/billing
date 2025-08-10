from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from authenticate import models as auth_model

def signup(request):
    if request.user.is_authenticated:return redirect("dashboard")
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'signup.html')
        
        if User.objects.filter(email=email).exists():
            print("yess")
            messages.error(request, 'Email already exists.')
            return render(request, 'signup.html')
        
        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        messages.success(request, 'Successfully signed up!')
        return redirect('dashboard')
    
    return render(request, 'signup.html')

def signin(request):
    if request.user.is_authenticated:return redirect("dashboard")
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Successfully signed in!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'signin.html')

def forgot_password(request):
    if request.user.is_authenticated:return redirect("dashboard")
    if request.method == 'POST':
        email = str(request.POST.get('email')).strip()
        if User.objects.filter(email=email).exists():
            messages.success(request, 'Check your email for password reset')
            return redirect('signin')
        else:
            messages.error(request, 'User with this email does not exists!')
    return render(request, 'forgot-password.html')

def send_password_reset_link(email):
    return True

def signout(request):
    logout(request)
    messages.success(request, 'Successfully signed out!')
    return redirect('signin')
