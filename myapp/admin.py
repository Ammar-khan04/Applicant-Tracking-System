from django.contrib import admin

from .models import UserProfile, Job, Application

# Register your models here.

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
	list_display = ['user', 'role', 'contact']
	list_filter = ['role']
	search_fields = ['user__username', 'user__email']


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
	list_display = ['title', 'location', 'job_type', 'posted_by', 'is_active', 'created_at']
	list_filter = ['is_active', 'job_type', 'created_at']
	search_fields = ['title', 'description', 'location', 'required_skills']
	date_hierarchy = 'created_at'


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
	list_display = ['full_name', 'job', 'applicant', 'status', 'applied_at']
	list_filter = ['status', 'applied_at']
	search_fields = ['full_name', 'email', 'job__title']
	date_hierarchy = 'applied_at'
