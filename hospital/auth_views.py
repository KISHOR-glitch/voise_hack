from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import UserProfile


# ==========================================
# REGISTRATION VIEW
# ==========================================
def register(request):
    """
    User registration view - Create new account
    """
    if request.method == 'GET':
        return render(request, 'hospital/auth/register.html')
    
    elif request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        password_confirm = request.POST.get('password_confirm', '')
        
        # Validation
        if not username or not email or not password:
            messages.error(request, 'All fields are required!')
            return render(request, 'hospital/auth/register.html')
        
        if password != password_confirm:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'hospital/auth/register.html')
        
        if len(password) < 6:
            messages.error(request, 'Password must be at least 6 characters!')
            return render(request, 'hospital/auth/register.html')
        
        # Check if user exists
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return render(request, 'hospital/auth/register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return render(request, 'hospital/auth/register.html')
        
        # Create user
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            messages.success(request, f'Account created! Please log in with your credentials.')
            # Redirect to login instead of auto-logging in
            return redirect('hospital:root_login')
        except Exception as e:
            messages.error(request, f'Error creating account: {str(e)}')
            return render(request, 'hospital/auth/register.html')


# ==========================================
# LOGIN VIEW
# ==========================================
def login_view(request):
    """
    User login view - Authenticate user
    """
    from django.urls import reverse

    next_url = request.GET.get('next') or request.POST.get('next') or None
    # default to home after login if no next provided
    if not next_url:
        try:
            next_url = reverse('hospital:home')
        except Exception:
            next_url = '/home/'

    if request.method == 'GET':
        return render(request, 'hospital/auth/login.html', {'next': next_url})

    elif request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')

        if not username or not password:
            messages.error(request, 'Please enter username and password!')
            return render(request, 'hospital/auth/login.html', {'next': next_url})

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            # Always redirect to next (which defaults to home)
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password!')
            return render(request, 'hospital/auth/login.html', {'next': next_url})


# ==========================================
# LOGOUT VIEW
# ==========================================
def logout_view(request):
    """
    User logout view
    """
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('hospital:login')


# ==========================================
# USER DASHBOARD
# ==========================================
@login_required(login_url='hospital:login')
def dashboard(request):
    """
    User dashboard showing their medical profile and history
    """
    user_profile = UserProfile.objects.filter(user=request.user).first()
    
    context = {
        'user_profile': user_profile,
        'has_profile': user_profile is not None,
    }
    
    if user_profile:
        # Get visit history
        visit_history = user_profile.hospital_visits.all()[:20]
        context['visit_history'] = visit_history
    
    return render(request, 'hospital/auth/dashboard.html', context)


# ==========================================
# PROFILE HISTORY VIEW
# ==========================================
@login_required(login_url='hospital:login')
def profile_history(request):
    """
    Show complete update history of user's medical profile
    """
    user_profile = UserProfile.objects.filter(user=request.user).first()
    
    if not user_profile:
        messages.error(request, 'Please create your medical profile first.')
        return redirect('hospital:upload_report')
    
    # Get all updates sorted by date
    updates = []
    
    # Add creation
    updates.append({
        'date': user_profile.created_at,
        'type': 'Created',
        'description': 'Medical profile created',
    })
    
    # Add updates
    if user_profile.updated_at != user_profile.created_at:
        updates.append({
            'date': user_profile.updated_at,
            'type': 'Updated',
            'description': 'Medical information updated',
        })
    
    # Add hospital visits
    visits = user_profile.hospital_visits.all()
    for visit in visits:
        updates.append({
            'date': visit.visit_date,
            'type': 'Hospital Visit',
            'description': f'Visited {visit.hospital.name}',
            'hospital': visit.hospital,
            'treatment': visit.treatment,
        })
    
    # Sort by date (newest first)
    updates.sort(key=lambda x: x['date'], reverse=True)
    
    context = {
        'user_profile': user_profile,
        'updates': updates,
    }
    
    return render(request, 'hospital/auth/profile_history.html', context)
