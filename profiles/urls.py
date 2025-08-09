from django.urls import path
from . import views

app_name = 'profiles'

urlpatterns = [
    # Main pages
    path('', views.homepage, name='homepage'),
    path('person/<int:person_id>/', views.person_detail, name='person_detail'),
    
    # HTMX endpoints
    path('htmx/education/<int:person_id>/', views.get_education_htmx, name='education_htmx'),
    path('htmx/expertise/<int:person_id>/', views.get_expertise_htmx, name='expertise_htmx'),
    path('htmx/job-history/<int:person_id>/', views.get_job_history_htmx, name='job_history_htmx'),
    path('htmx/projects/<int:person_id>/', views.get_projects_htmx, name='projects_htmx'),
    path('htmx/filter-projects/<int:person_id>/', views.filter_projects_htmx, name='filter_projects_htmx'),
]
