from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    path('', views.jobs_list, name='jobs_list'),
    path('<int:pk>/', views.job_detail, name='job_detail'),
    path('<int:pk>/save/', views.save_job, name='save_job'),
    path('<int:pk>/apply/', views.apply_job, name='apply_job'),
    path('saved/', views.saved_jobs, name='saved_jobs'),
    path('applied/', views.applied_jobs, name='applied_jobs'),
]