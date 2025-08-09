from django.shortcuts import render, get_object_or_404
from .models import Person, Education, Expertise, JobHistory, Project


def homepage(request):
    """Main homepage showing both profiles"""
    people = Person.objects.filter(is_active=True).order_by('name')
    
    context = {
        'people': people,
    }
    return render(request, 'profiles/homepage.html', context)


def person_detail(request, person_id):
    """Detailed view of a single person's profile"""
    person = get_object_or_404(Person, id=person_id, is_active=True)
    
    education = person.education.all()
    expertise = person.expertise.all()
    job_history = person.job_history.all()
    projects = person.projects.all()
    
    context = {
        'person': person,
        'education': education,
        'expertise': expertise,
        'job_history': job_history,
        'projects': projects,
    }
    return render(request, 'profiles/person_detail.html', context)


def get_education_htmx(request, person_id):
    """HTMX endpoint for education section"""
    person = get_object_or_404(Person, id=person_id, is_active=True)
    education = person.education.all()
    
    return render(request, 'profiles/partials/education.html', {
        'education': education,
        'person': person
    })


def get_expertise_htmx(request, person_id):
    """HTMX endpoint for expertise section"""
    person = get_object_or_404(Person, id=person_id, is_active=True)
    expertise = person.expertise.all()
    
    # Group expertise by category
    expertise_by_category = {}
    for skill in expertise:
        category = skill.get_category_display()
        if category not in expertise_by_category:
            expertise_by_category[category] = []
        expertise_by_category[category].append(skill)
    
    return render(request, 'profiles/partials/expertise.html', {
        'expertise_by_category': expertise_by_category,
        'person': person
    })


def get_job_history_htmx(request, person_id):
    """HTMX endpoint for job history section"""
    person = get_object_or_404(Person, id=person_id, is_active=True)
    job_history = person.job_history.all()
    
    return render(request, 'profiles/partials/job_history.html', {
        'job_history': job_history,
        'person': person
    })


def get_projects_htmx(request, person_id):
    """HTMX endpoint for projects section"""
    person = get_object_or_404(Person, id=person_id, is_active=True)
    projects = person.projects.all()
    
    return render(request, 'profiles/partials/projects.html', {
        'projects': projects,
        'person': person
    })


def filter_projects_htmx(request, person_id):
    """HTMX endpoint for filtering projects by type or status"""
    person = get_object_or_404(Person, id=person_id, is_active=True)
    
    project_type = request.GET.get('type', '')
    status = request.GET.get('status', '')
    
    projects = person.projects.all()
    
    if project_type:
        projects = projects.filter(project_type=project_type)
    
    if status:
        projects = projects.filter(status=status)
    
    return render(request, 'profiles/partials/projects.html', {
        'projects': projects,
        'person': person
    })
