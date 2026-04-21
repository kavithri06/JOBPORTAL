from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Job, Application, Profile
from .forms import JobForm, ApplicationForm, JobSearchForm


def home(request):
    # Show latest 6 jobs on home page
    jobs = Job.objects.filter(is_active=True)[:6]
    return render(request, 'jobs/home.html', {'jobs': jobs})


def job_list(request):
    jobs = Job.objects.filter(is_active=True)
    form = JobSearchForm(request.GET)

    if form.is_valid():
        keyword = form.cleaned_data.get('keyword')
        location = form.cleaned_data.get('location')
        job_type = form.cleaned_data.get('job_type')

        if keyword:
            # Search in both title and description
            jobs = jobs.filter(Q(title__icontains=keyword) | Q(description__icontains=keyword))
        if location:
            jobs = jobs.filter(location__icontains=location)
        if job_type:
            jobs = jobs.filter(job_type=job_type)

    return render(request, 'jobs/job_list.html', {'jobs': jobs, 'form': form})


def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)

    # Check if user already applied
    already_applied = False
    if request.user.is_authenticated:
        already_applied = Application.objects.filter(job=job, applicant=request.user).exists()

    return render(request, 'jobs/job_detail.html', {
        'job': job,
        'already_applied': already_applied
    })


@login_required
def post_job(request):
    # Only recruiters can post jobs
    try:
        profile = Profile.objects.get(user=request.user)
        if profile.role != 'recruiter':
            messages.error(request, 'Only recruiters can post jobs.')
            return redirect('job_list')
    except Profile.DoesNotExist:
        messages.error(request, 'Please complete your profile first.')
        return redirect('job_list')

    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.recruiter = request.user
            job.save()
            messages.success(request, 'Job posted successfully!')
            return redirect('job_detail', pk=job.pk)
    else:
        form = JobForm()

    return render(request, 'jobs/post_job.html', {'form': form})


@login_required
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk)

    # Check if already applied
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.warning(request, 'You already applied for this job.')
        return redirect('job_detail', pk=pk)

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
        form = ApplicationForm()

    return render(request, 'jobs/apply_job.html', {'form': form, 'job': job})


@login_required
def my_applications(request):
    # Job seeker sees their own applications
    applications = Application.objects.filter(applicant=request.user)
    return render(request, 'jobs/my_applications.html', {'applications': applications})


@login_required
def recruiter_dashboard(request):
    # Recruiter sees all jobs they posted and total applications
    jobs = Job.objects.filter(recruiter=request.user)
    return render(request, 'jobs/recruiter_dashboard.html', {'jobs': jobs})


@login_required
def job_applications(request, pk):
    # Recruiter views all applications for a specific job
    job = get_object_or_404(Job, pk=pk, recruiter=request.user)
    applications = Application.objects.filter(job=job)
    return render(request, 'jobs/job_applications.html', {'job': job, 'applications': applications})


@login_required
def update_application_status(request, pk):
    application = get_object_or_404(Application, pk=pk)

    # Make sure only the job's recruiter can update status
    if application.job.recruiter != request.user:
        messages.error(request, 'You are not allowed to do this.')
        return redirect('recruiter_dashboard')

    new_status = request.POST.get('status')
    if new_status in ['pending', 'reviewed', 'accepted', 'rejected']:
        application.status = new_status
        application.save()
        messages.success(request, f'Application status updated to {new_status}.')

    return redirect('job_applications', pk=application.job.pk)


@login_required
def delete_job(request, pk):
    job = get_object_or_404(Job, pk=pk, recruiter=request.user)
    job.delete()
    messages.success(request, 'Job deleted.')
    return redirect('recruiter_dashboard')
