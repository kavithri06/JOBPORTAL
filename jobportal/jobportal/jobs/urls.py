from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('jobs/', views.job_list, name='job_list'),
    path('jobs/<int:pk>/', views.job_detail, name='job_detail'),
    path('jobs/post/', views.post_job, name='post_job'),
    path('jobs/<int:pk>/apply/', views.apply_job, name='apply_job'),
    path('jobs/<int:pk>/delete/', views.delete_job, name='delete_job'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('dashboard/', views.recruiter_dashboard, name='recruiter_dashboard'),
    path('dashboard/jobs/<int:pk>/applications/', views.job_applications, name='job_applications'),
    path('applications/<int:pk>/update-status/', views.update_application_status, name='update_application_status'),
]
