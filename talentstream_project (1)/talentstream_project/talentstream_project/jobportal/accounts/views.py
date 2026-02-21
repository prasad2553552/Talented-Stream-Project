from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import RegisterForm, ProfileForm, LoginForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from .tokens import generate_otp, verify_otp, OTP_STORE

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password'],
                first_name=data.get('first_name',''),
                last_name=data.get('last_name',''),
                is_active=False
            )
            # create profile
            from .models import Profile
            Profile.objects.create(user=user)
            # send otp
            otp = generate_otp(user.email)
            send_mail('Your OTP', f'Your OTP is {otp}', 'no-reply@example.com', [user.email])
            request.session['pending_user'] = user.email
            return redirect('accounts:otp_verify')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def otp_verify(request):
    pending = request.session.get('pending_user')
    if not pending:
        return redirect('accounts:register')
    if request.method == 'POST':
        code = request.POST.get('otp')
        if verify_otp(pending, code):
            user = User.objects.get(email=pending)
            user.is_active = True
            user.save()
            del request.session['pending_user']
            messages.success(request, 'Email verified. You can now login.')
            return redirect('accounts:login')
        else:
            messages.error(request, 'Invalid OTP.')
    return render(request, 'accounts/otp_verify.html', {'email': pending})

from django.contrib.auth.forms import PasswordResetForm, SetPasswordForm
from django.utils.crypto import get_random_string

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('accounts:dashboard')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def forgot_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            user = User.objects.get(email=email)
            otp = generate_otp(email)
            send_mail('Reset OTP', f'Your password reset OTP is {otp}', 'no-reply@example.com', [email])
            request.session['reset_user'] = email
            return redirect('accounts:reset_password')
        except User.DoesNotExist:
            messages.error(request, 'No user with that email.')
    return render(request, 'accounts/forgot_password.html')

def reset_password(request):
    pending = request.session.get('reset_user')
    if not pending:
        return redirect('accounts:forgot_password')
    if request.method == 'POST':
        otp = request.POST.get('otp')
        new = request.POST.get('new_password')
        confirm = request.POST.get('confirm_password')
        if new != confirm:
            messages.error(request,'Passwords do not match.')
        elif verify_otp(pending, otp):
            user = User.objects.get(email=pending)
            user.set_password(new)
            user.save()
            del request.session['reset_user']
            messages.success(request,'Password reset. Login now.')
            return redirect('accounts:login')
        else:
            messages.error(request,'Invalid OTP.')
    return render(request, 'accounts/reset_password.html', {'email': pending})

@login_required
def dashboard(request):
    # show recommended jobs, saved jobs, applied jobs summary
    from jobs.models import Job, SavedJob, AppliedJob
    recommended = Job.objects.all()[:5]
    saved = SavedJob.objects.filter(user=request.user)
    applied = AppliedJob.objects.filter(user=request.user)
    return render(request, 'accounts/dashboard.html', {
        'recommended': recommended, 'saved': saved, 'applied': applied
    })

@login_required
def profile_edit(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request,'Profile saved.')
            return redirect('accounts:dashboard')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'accounts/profile_edit.html', {'form': form})



def logout_view(request):
    logout(request)
    return redirect('login')  # 'login' is the name of your login URL pattern

