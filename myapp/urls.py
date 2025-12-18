from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Applicant URLs
    path('jobs/', views.job_list, name='job_list'),
    path('jobs/<int:job_id>/', views.job_detail, name='job_detail'),
    path('jobs/<int:job_id>/apply/', views.apply_job, name='apply_job'),
    path('my-applications/', views.my_applications, name='my_applications'),
    
    # Recruiter URLs
    path('recruiter/dashboard/', views.recruiter_dashboard, name='recruiter_dashboard'),
    path('recruiter/jobs/create/', views.create_job, name='create_job'),
    path('recruiter/jobs/<int:job_id>/edit/', views.edit_job, name='edit_job'),
    path('recruiter/jobs/<int:job_id>/delete/', views.delete_job, name='delete_job'),
    path('recruiter/jobs/<int:job_id>/applications/', views.view_applications, name='view_applications'),
    path('recruiter/applications/<int:application_id>/update/', views.update_application_status, name='update_application_status'),
    path('recruiter/applications/', views.applications_dashboard, name='applications_dashboard'),
]
