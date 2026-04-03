from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings
from .models import Profile
from .forms import ExpertRegistrationForm
import random

# 1. LANDING PAGE
def landing_view(request):
    return render(request, 'talents/landing.html')

# 2. TRAFFIC CONTROLLER (Post-Login)
@login_required
def login_redirect(request):
    try:
        profile = request.user.profile
        if profile.role == 'recruiter':
            return redirect('talent_list')
        return redirect('expert_dashboard')
    except Profile.DoesNotExist:
        return redirect('landing')

# 3. EXPERT REGISTRATION + EMAIL
def register_expert(request):
    if request.method == 'POST':
        form = ExpertRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            profile = form.save(commit=False)
            profile.user = user
            profile.role = 'expert'
            profile.app_submitted = True
            profile.save()

            # 📩 Send Welcome Email (Wrapped in safety block)
            try:
                send_mail(
                    'Welcome to PHP-Elite | Next Steps',
                    f'Hi {user.username},\n\nYour application is received. Please login to take your PHP MCQ Test and complete verification.\n\nRegards,\nAdmin',
                    settings.EMAIL_HOST_USER,
                    [user.email],
                    fail_silently=True,
                )
            except Exception as e:
                print(f"Expert Welcome Email Failed: {e}")

            return redirect('login') 
    else:
        form = ExpertRegistrationForm()
    return render(request, 'talents/register_expert.html', {'form': form})

# 4. RECRUITER REGISTRATION + EMAIL
def register_recruiter(request):
    if request.method == 'POST':
        user = User.objects.create_user(
            username=request.POST.get('username'),
            email=request.POST.get('email'),
            password=request.POST.get('password')
        )
        profile = Profile.objects.create(
            user=user, 
            role='recruiter', 
            company_name=request.POST.get('company')
        )

        # 📩 Send Recruiter Welcome Email (Wrapped in safety block)
        try:
            send_mail(
                'Account Activated | PHP-Elite',
                f'Hello {user.username},\n\nYour recruiter account for {profile.company_name} is now active. You can now search our vetted PHP talent pool.',
                settings.EMAIL_HOST_USER,
                [user.email],
                fail_silently=True,
            )
        except Exception as e:
            print(f"Recruiter Welcome Email Failed: {e}")

        return redirect('login')
    return render(request, 'talents/register_recruiter.html')

# 5. PHP MCQ TEST ENGINE
PHP_QUESTIONS = [
    {'q': 'What does PHP stand for?', 'a': 'Hypertext Preprocessor', 'o': ['Personal Home Page', 'Hypertext Preprocessor', 'Pre-Hypertext Processor']},
    {'q': 'Which symbol starts a variable in PHP?', 'a': '$', 'o': ['&', '!', '$', '#']},
    {'q': 'Which function is used to echo text?', 'a': 'echo', 'o': ['print_line', 'echo', 'display']},
    {'q': 'PHP is a ___ side language.', 'a': 'Server', 'o': ['Client', 'Server', 'Both']},
]

@login_required
def php_test(request):
    if request.method == 'POST':
        score = 0
        for i in range(len(PHP_QUESTIONS)):
            ans = request.POST.get(f'q{i}')
            if ans == PHP_QUESTIONS[i]['a']:
                score += 1
        
        profile = request.user.profile
        profile.test_completed = True
        profile.test_score = score
        profile.save()
        return redirect('expert_dashboard')
    
    return render(request, 'talents/php_test.html', {'questions': PHP_QUESTIONS})

# 6. EXPERT DASHBOARD
@login_required
def expert_dashboard(request):
    profile = request.user.profile
    return render(request, 'talents/expert_dashboard.html', {'profile': profile})

# 7. PAYMENT SUCCESS LOGIC
@login_required
def payment_success(request):
    profile = request.user.profile
    profile.payment_done = True
    profile.save()
    
    # 📩 Send Payment Confirmation Email (Wrapped in safety block)
    try:
        send_mail(
            'Payment Successful | PHP-Elite Verification',
            f'Hi {request.user.username},\n\nWe have received your verification fee of ₹500. Our admin team will now review your test score ({profile.test_score}/4) and profile for final verification.\n\nRegards,\nPHP-Elite Team',
            settings.EMAIL_HOST_USER,
            [request.user.email],
            fail_silently=True,  # This prevents the page from crashing if email fails
        )
    except Exception as e:
        # This will show up in your Render Logs, but the user won't see an error
        print(f"EMAIL ERROR: {e}")
        
    return redirect('expert_dashboard')

# 8. RECRUITER TALENT LIST + FILTERS
@login_required
def talent_list(request):
    # Only show verified experts to recruiters
    talents = Profile.objects.filter(role='expert', is_verified=True)
    
    # Search Filters
    loc = request.GET.get('location')
    frame = request.GET.get('framework')
    
    if loc:
        talents = talents.filter(location__icontains=loc)
    if frame:
        talents = talents.filter(framework__icontains=frame)
        
    return render(request, 'talents/talent_list.html', {'talents': talents})

@login_required
def expert_detail(request, pk):
    # Only recruiters or the expert themselves should see this
    expert_profile = Profile.objects.get(pk=pk)
    return render(request, 'talents/expert_detail.html', {'expert': expert_profile})