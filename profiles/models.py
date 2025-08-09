from django.db import models
from django.utils import timezone


class Person(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    bio = models.TextField()
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    website = models.URLField(blank=True)
    profile_image = models.ImageField(upload_to='profiles/', blank=True)
    location = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Education(models.Model):
    DEGREE_CHOICES = [
        ('BS', 'Bachelor of Science'),
        ('BA', 'Bachelor of Arts'),
        ('MS', 'Master of Science'),
        ('MA', 'Master of Arts'),
        ('MBA', 'Master of Business Administration'),
        ('PhD', 'Doctor of Philosophy'),
        ('JD', 'Juris Doctor'),
        ('MD', 'Doctor of Medicine'),
        ('OTHER', 'Other'),
    ]

    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='education')
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=10, choices=DEGREE_CHOICES)
    field_of_study = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    gpa = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    description = models.TextField(blank=True)
    is_current = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.person.name} - {self.degree} in {self.field_of_study} at {self.institution}"


class Expertise(models.Model):
    PROFICIENCY_CHOICES = [
        ('BEGINNER', 'Beginner'),
        ('INTERMEDIATE', 'Intermediate'),
        ('ADVANCED', 'Advanced'),
        ('EXPERT', 'Expert'),
    ]

    CATEGORY_CHOICES = [
        ('PROGRAMMING', 'Programming Languages'),
        ('FRAMEWORK', 'Frameworks & Libraries'),
        ('DATABASE', 'Databases'),
        ('CLOUD', 'Cloud Platforms'),
        ('TOOL', 'Tools & Software'),
        ('SOFT_SKILL', 'Soft Skills'),
        ('DOMAIN', 'Domain Knowledge'),
        ('OTHER', 'Other'),
    ]

    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='expertise')
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    proficiency = models.CharField(max_length=15, choices=PROFICIENCY_CHOICES)
    years_experience = models.PositiveIntegerField(null=True, blank=True)
    description = models.TextField(blank=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['category', '-proficiency', 'name']
        unique_together = ('person', 'name')

    def __str__(self):
        return f"{self.person.name} - {self.name} ({self.proficiency})"


class JobHistory(models.Model):
    EMPLOYMENT_TYPE_CHOICES = [
        ('FULL_TIME', 'Full-time'),
        ('PART_TIME', 'Part-time'),
        ('CONTRACT', 'Contract'),
        ('FREELANCE', 'Freelance'),
        ('INTERNSHIP', 'Internship'),
    ]

    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='job_history')
    company = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    employment_type = models.CharField(max_length=15, choices=EMPLOYMENT_TYPE_CHOICES, default='FULL_TIME')
    location = models.CharField(max_length=100, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)
    description = models.TextField()
    achievements = models.TextField(blank=True)
    technologies_used = models.TextField(blank=True, help_text="Comma-separated list of technologies")
    company_website = models.URLField(blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.person.name} - {self.position} at {self.company}"

    def get_technologies_list(self):
        if self.technologies_used:
            return [tech.strip() for tech in self.technologies_used.split(',')]
        return []


class Project(models.Model):
    STATUS_CHOICES = [
        ('PLANNING', 'Planning'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
        ('ON_HOLD', 'On Hold'),
        ('CANCELLED', 'Cancelled'),
    ]

    TYPE_CHOICES = [
        ('PERSONAL', 'Personal'),
        ('PROFESSIONAL', 'Professional'),
        ('OPEN_SOURCE', 'Open Source'),
        ('ACADEMIC', 'Academic'),
        ('CLIENT', 'Client Work'),
    ]

    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=200)
    description = models.TextField()
    project_type = models.CharField(max_length=15, choices=TYPE_CHOICES)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PLANNING')
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    technologies_used = models.TextField(help_text="Comma-separated list of technologies")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    image = models.ImageField(upload_to='projects/', blank=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_featured', 'order', '-start_date']

    def __str__(self):
        return f"{self.person.name} - {self.title}"

    def get_technologies_list(self):
        return [tech.strip() for tech in self.technologies_used.split(',')]
