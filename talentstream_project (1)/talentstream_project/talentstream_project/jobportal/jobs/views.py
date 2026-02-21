from django.shortcuts import render, get_object_or_404, redirect
from .models import Job, SavedJob, AppliedJob
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def jobs_list(request):
    jobs = Job.objects.all().order_by('-posted_at')
    return render(request, 'jobs/jobs_list.html', {'jobs': jobs})

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, 'jobs/job_detail.html', {'job': job})

@login_required
def save_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    SavedJob.objects.get_or_create(user=request.user, job=job)
    messages.success(request,'Saved job.')
    return redirect('jobs:job_detail', pk=pk)

@login_required
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    AppliedJob.objects.get_or_create(user=request.user, job=job)
    messages.success(request,'Applied to job.')
    return redirect('jobs:applied_jobs')

@login_required
def saved_jobs(request):
    saved = SavedJob.objects.filter(user=request.user)
    return render(request, 'jobs/saved_jobs.html', {'saved': saved})

@login_required
def applied_jobs(request):
    applied = AppliedJob.objects.filter(user=request.user)
    return render(request, 'jobs/applied_jobs.html', {'applied': applied})
