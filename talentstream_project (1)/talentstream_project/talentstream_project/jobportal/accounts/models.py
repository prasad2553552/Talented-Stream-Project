from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, blank=True)
    resume = models.FileField(upload_to='resumes/', null=True, blank=True)
    # job status example: Screening, Shortlisted, Interviewing, Selected
    job_status = models.CharField(max_length=50, blank=True)

    def _str_(self):
        return f"{self.user.username}'s profile"