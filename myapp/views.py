from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.mail import send_mail
from django.conf import settings
from .models import Job, Application, UserProfile
from .forms import JobForm, ApplicationForm, RegistrationForm


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            
            UserProfile.objects.create(
                user=user,
                role=form.cleaned_data['role'],
                contact=form.cleaned_data.get('contact', '')
            )
            
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
    else:
        form = RegistrationForm()
    
    return render(request, 'myapp/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            if hasattr(user, 'profile') and user.profile.role == 'recruiter':
                return redirect('recruiter_dashboard')
            return redirect('job_list')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'myapp/login.html')


def user_logout(request):
    logout(request)
    messages.success(request, 'Logged out successfully')
    return redirect('login')


def job_list(request):
    query = request.GET.get('q', '')
    jobs = Job.objects.filter(is_active=True)
    
    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) | 
            Q(description__icontains=query) | 
            Q(location__icontains=query)
        )
    
    return render(request, 'myapp/job_list.html', {'jobs': jobs, 'query': query})


def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id, is_active=True)
    
    has_applied = False
    if request.user.is_authenticated:
        has_applied = Application.objects.filter(job=job, applicant=request.user).exists()
    
    return render(request, 'myapp/job_detail.html', {'job': job, 'has_applied': has_applied})


@login_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, is_active=True)
    
    # Check if already applied
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.warning(request, 'You have already applied for this job')
        return redirect('job_detail', job_id=job_id)
    
    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.applicant = request.user
            application.save()
            
            messages.success(request, 'Application submitted successfully!')
            return redirect('my_applications')
    else:
        # Pre-fill form with user data
        initial_data = {
            'full_name': f"{request.user.first_name} {request.user.last_name}".strip(),
            'email': request.user.email,
            'contact': request.user.profile.contact if hasattr(request.user, 'profile') else ''
        }
        form = ApplicationForm(initial=initial_data)
    
    return render(request, 'myapp/apply_job.html', {'form': form, 'job': job})


@login_required
def my_applications(request):
    applications = Application.objects.filter(applicant=request.user)
    return render(request, 'myapp/my_applications.html', {'applications': applications})


# Recruiter Views
@login_required
def recruiter_dashboard(request):
    if not hasattr(request.user, 'profile') or request.user.profile.role != 'recruiter':
        messages.error(request, 'Access denied. Recruiter access only.')
        return redirect('job_list')
    
    jobs = Job.objects.filter(posted_by=request.user)
    return render(request, 'myapp/recruiter_dashboard.html', {'jobs': jobs})


@login_required
def create_job(request):
    if not hasattr(request.user, 'profile') or request.user.profile.role != 'recruiter':
        messages.error(request, 'Access denied. Recruiter access only.')
        return redirect('job_list')
    
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.posted_by = request.user
            job.save()
            
            messages.success(request, 'Job posted successfully!')
            return redirect('recruiter_dashboard')
    else:
        form = JobForm()
    
    return render(request, 'myapp/create_job.html', {'form': form})


@login_required
def edit_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, posted_by=request.user)
    
    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job updated successfully!')
            return redirect('recruiter_dashboard')
    else:
        form = JobForm(instance=job)
    
    return render(request, 'myapp/edit_job.html', {'form': form, 'job': job})


@login_required
def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, posted_by=request.user)
    if request.method == 'POST':
        job.delete()
        messages.success(request, 'Job deleted successfully.')
        return redirect('recruiter_dashboard')
    return render(request, 'myapp/delete_job_confirm.html', {'job': job})


@login_required
def view_applications(request, job_id):
    job = get_object_or_404(Job, id=job_id, posted_by=request.user)
    applications = Application.objects.filter(job=job)
    
    # Filter by status if provided
    status_filter = request.GET.get('status')
    if status_filter:
        applications = applications.filter(status=status_filter)
    
    return render(request, 'myapp/view_applications.html', {
        'job': job,
        'applications': applications,
        'status_choices': Application.STATUS_CHOICES,
        'current_status': status_filter
    })


@login_required
def applications_dashboard(request):
    if not hasattr(request.user, 'profile') or request.user.profile.role != 'recruiter':
        messages.error(request, 'Access denied. Recruiter access only.')
        return redirect('job_list')

    jobs = Job.objects.filter(posted_by=request.user)
    job_filter = request.GET.get('job')
    status_filter = request.GET.get('status')

    applications = Application.objects.filter(job__posted_by=request.user)
    if job_filter:
        applications = applications.filter(job_id=job_filter)
    if status_filter:
        applications = applications.filter(status=status_filter)

    applications = applications.select_related('job', 'applicant')

    return render(request, 'myapp/applications_dashboard.html', {
        'applications': applications,
        'jobs': jobs,
        'selected_job': job_filter,
        'status_choices': Application.STATUS_CHOICES,
        'selected_status': status_filter,
    })


@login_required
def update_application_status(request, application_id):
    application = get_object_or_404(Application, id=application_id, job__posted_by=request.user)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status:
            application.status = new_status
            application.save()
            messages.success(request, 'Application status updated successfully!')

            # Optional email notification to applicant
            subject = f"Update on your application for {application.job.title}"
            body = (
                f"Hi {application.full_name},\n\n"
                f"Your application status has been updated to: {application.get_status_display()}.\n"
                f"Job: {application.job.title}\n"
                f"Location: {application.job.location}\n\n"
                "Thank you for your interest."
            )
            try:
                send_mail(subject, body, getattr(settings, 'DEFAULT_FROM_EMAIL', None), [application.email])
            except Exception:
                # Avoid breaking flow if email isn't configured
                pass
    
    return redirect('view_applications', job_id=application.job.id)


def home(request):
    return render(request, 'myapp/home.html')
