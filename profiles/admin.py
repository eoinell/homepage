from django.contrib import admin
from .models import Person, Education, Expertise, JobHistory, Project


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'email', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'title', 'email']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['person', 'institution', 'degree', 'field_of_study', 'start_date', 'is_current']
    list_filter = ['degree', 'is_current', 'start_date']
    search_fields = ['person__name', 'institution', 'field_of_study']
    readonly_fields = ['created_at']


@admin.register(Expertise)
class ExpertiseAdmin(admin.ModelAdmin):
    list_display = ['person', 'name', 'category', 'proficiency', 'is_featured']
    list_filter = ['category', 'proficiency', 'is_featured']
    search_fields = ['person__name', 'name']
    readonly_fields = ['created_at']


@admin.register(JobHistory)
class JobHistoryAdmin(admin.ModelAdmin):
    list_display = ['person', 'company', 'position', 'employment_type', 'start_date', 'is_current']
    list_filter = ['employment_type', 'is_current', 'start_date']
    search_fields = ['person__name', 'company', 'position']
    readonly_fields = ['created_at']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['person', 'title', 'project_type', 'status', 'is_featured', 'start_date']
    list_filter = ['project_type', 'status', 'is_featured', 'start_date']
    search_fields = ['person__name', 'title', 'description']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-is_featured', 'order', '-start_date']
