#!/usr/bin/env python
"""
Sample data loader for homepage project.
Run this script to populate the database with sample data for you and your wife.
"""

from profiles.models import Person, Education, Expertise, JobHistory, Project
from django.utils import timezone
from datetime import date, datetime

def load_sample_data():
    """Load sample data for two people"""
    
    # Clear existing data
    Person.objects.all().delete()
    
    # Create first person (adjust with your details)
    person1 = Person.objects.create(
        name="John Doe",
        title="Full Stack Developer & Software Architect",
        bio="Passionate full-stack developer with 8+ years of experience building scalable web applications. Expert in Django, React, and cloud technologies. Love solving complex problems and mentoring junior developers.",
        email="john.doe@example.com",
        phone="+1-555-0123",
        linkedin="https://linkedin.com/in/johndoe",
        github="https://github.com/johndoe",
        website="https://johndoe.dev",
        location="San Francisco, CA",
        is_active=True
    )
    
    # Create second person (adjust with your wife's details)
    person2 = Person.objects.create(
        name="Jane Doe",
        title="UX Designer & Digital Marketing Specialist",
        bio="Creative UX designer with a passion for user-centered design and digital marketing. 6+ years of experience in creating beautiful, functional interfaces and driving user engagement through data-driven strategies.",
        email="jane.doe@example.com",
        phone="+1-555-0124",
        linkedin="https://linkedin.com/in/janedoe",
        github="https://github.com/janedoe",
        website="https://janedoe.design",
        location="San Francisco, CA",
        is_active=True
    )
    
    # Education for Person 1
    Education.objects.create(
        person=person1,
        institution="Stanford University",
        degree="MS",
        field_of_study="Computer Science",
        start_date=date(2014, 9, 1),
        end_date=date(2016, 6, 15),
        gpa=3.85,
        description="Specialized in Machine Learning and Distributed Systems. Thesis on scalable microservices architecture."
    )
    
    Education.objects.create(
        person=person1,
        institution="UC Berkeley",
        degree="BS",
        field_of_study="Computer Science",
        start_date=date(2010, 8, 25),
        end_date=date(2014, 5, 20),
        gpa=3.7,
        description="Focus on software engineering and algorithms. Active member of the computer science club."
    )
    
    # Education for Person 2
    Education.objects.create(
        person=person2,
        institution="Art Center College of Design",
        degree="MS",
        field_of_study="Interaction Design",
        start_date=date(2016, 9, 1),
        end_date=date(2018, 6, 15),
        gpa=3.9,
        description="Advanced studies in user experience design, design thinking, and digital product strategy."
    )
    
    Education.objects.create(
        person=person2,
        institution="UCLA",
        degree="BA",
        field_of_study="Digital Media",
        start_date=date(2012, 9, 1),
        end_date=date(2016, 6, 15),
        gpa=3.8,
        description="Studied visual design, digital marketing, and multimedia production. Dean's list for 3 years."
    )
    
    # Expertise for Person 1
    expertise_data_1 = [
        ("Python", "PROGRAMMING", "EXPERT", 8, "Primary programming language for backend development"),
        ("JavaScript", "PROGRAMMING", "EXPERT", 8, "Frontend and Node.js development"),
        ("TypeScript", "PROGRAMMING", "ADVANCED", 5, "Type-safe JavaScript development"),
        ("Django", "FRAMEWORK", "EXPERT", 6, "Primary web framework for Python development"),
        ("React", "FRAMEWORK", "EXPERT", 6, "Frontend library for building user interfaces"),
        ("Next.js", "FRAMEWORK", "ADVANCED", 4, "React framework for production applications"),
        ("PostgreSQL", "DATABASE", "EXPERT", 7, "Primary database for most projects"),
        ("Redis", "DATABASE", "ADVANCED", 5, "Caching and session storage"),
        ("MongoDB", "DATABASE", "INTERMEDIATE", 3, "NoSQL database for specific use cases"),
        ("AWS", "CLOUD", "EXPERT", 6, "Primary cloud platform"),
        ("Docker", "TOOL", "EXPERT", 6, "Containerization and deployment"),
        ("Kubernetes", "TOOL", "ADVANCED", 4, "Container orchestration"),
        ("Git", "TOOL", "EXPERT", 8, "Version control"),
        ("Problem Solving", "SOFT_SKILL", "EXPERT", 8, "Analytical thinking and debugging"),
        ("Team Leadership", "SOFT_SKILL", "ADVANCED", 5, "Leading development teams"),
        ("Mentoring", "SOFT_SKILL", "ADVANCED", 6, "Teaching and guiding junior developers"),
    ]
    
    for name, category, proficiency, years, description in expertise_data_1:
        Expertise.objects.create(
            person=person1,
            name=name,
            category=category,
            proficiency=proficiency,
            years_experience=years,
            description=description,
            is_featured=(proficiency == "EXPERT")
        )
    
    # Expertise for Person 2
    expertise_data_2 = [
        ("Figma", "TOOL", "EXPERT", 6, "Primary design tool for UI/UX design"),
        ("Adobe Creative Suite", "TOOL", "EXPERT", 8, "Photoshop, Illustrator, After Effects"),
        ("Sketch", "TOOL", "ADVANCED", 5, "UI design and prototyping"),
        ("InVision", "TOOL", "ADVANCED", 4, "Prototyping and design collaboration"),
        ("HTML/CSS", "PROGRAMMING", "ADVANCED", 6, "Frontend markup and styling"),
        ("JavaScript", "PROGRAMMING", "INTERMEDIATE", 4, "Basic frontend interactivity"),
        ("User Research", "DOMAIN", "EXPERT", 6, "User interviews, surveys, usability testing"),
        ("Information Architecture", "DOMAIN", "EXPERT", 6, "Site mapping and content organization"),
        ("Interaction Design", "DOMAIN", "EXPERT", 6, "Creating intuitive user interactions"),
        ("Visual Design", "DOMAIN", "EXPERT", 8, "Typography, color theory, layout design"),
        ("Google Analytics", "TOOL", "ADVANCED", 5, "Web analytics and user behavior tracking"),
        ("Google Ads", "TOOL", "ADVANCED", 4, "PPC campaign management"),
        ("Social Media Marketing", "DOMAIN", "EXPERT", 6, "Content strategy and community management"),
        ("SEO", "DOMAIN", "ADVANCED", 5, "Search engine optimization"),
        ("Creative Thinking", "SOFT_SKILL", "EXPERT", 8, "Innovative problem solving"),
        ("Client Communication", "SOFT_SKILL", "EXPERT", 6, "Managing client relationships"),
    ]
    
    for name, category, proficiency, years, description in expertise_data_2:
        Expertise.objects.create(
            person=person2,
            name=name,
            category=category,
            proficiency=proficiency,
            years_experience=years,
            description=description,
            is_featured=(proficiency == "EXPERT")
        )
    
    # Job History for Person 1
    JobHistory.objects.create(
        person=person1,
        company="TechStart Inc.",
        position="Senior Full Stack Developer",
        employment_type="FULL_TIME",
        location="San Francisco, CA",
        start_date=date(2021, 3, 1),
        is_current=True,
        description="Lead development of core platform features serving 100K+ users. Architect scalable microservices and manage a team of 4 developers.",
        achievements="• Improved API response time by 40% through optimization\n• Led migration to microservices architecture\n• Mentored 3 junior developers to mid-level positions\n• Implemented CI/CD pipeline reducing deployment time by 60%",
        technologies_used="Python, Django, React, PostgreSQL, Redis, AWS, Docker, Kubernetes",
        company_website="https://techstart.com"
    )
    
    JobHistory.objects.create(
        person=person1,
        company="Digital Solutions Corp",
        position="Full Stack Developer",
        employment_type="FULL_TIME",
        location="San Francisco, CA",
        start_date=date(2018, 6, 1),
        end_date=date(2021, 2, 28),
        description="Developed and maintained multiple client web applications. Collaborated with design team to implement pixel-perfect UIs.",
        achievements="• Built 8 custom web applications from scratch\n• Reduced page load times by 50% through optimization\n• Integrated third-party APIs for payment processing\n• Established coding standards and best practices",
        technologies_used="Python, Django, JavaScript, React, PostgreSQL, AWS",
        company_website="https://digitalsolutions.com"
    )
    
    JobHistory.objects.create(
        person=person1,
        company="StartupXYZ",
        position="Junior Software Developer",
        employment_type="FULL_TIME",
        location="San Francisco, CA",
        start_date=date(2016, 7, 1),
        end_date=date(2018, 5, 31),
        description="Entry-level position developing features for early-stage startup. Learned modern web development practices and agile methodologies.",
        achievements="• Contributed to MVP development that secured Series A funding\n• Implemented user authentication and authorization system\n• Participated in code reviews and pair programming sessions",
        technologies_used="Python, Flask, JavaScript, MySQL, Git",
    )
    
    # Job History for Person 2
    JobHistory.objects.create(
        person=person2,
        company="Creative Agency Pro",
        position="Senior UX Designer",
        employment_type="FULL_TIME",
        location="San Francisco, CA",
        start_date=date(2020, 1, 1),
        is_current=True,
        description="Lead UX design for high-profile client projects. Conduct user research and create comprehensive design systems.",
        achievements="• Redesigned e-commerce platform increasing conversion by 35%\n• Led design team of 5 designers\n• Established design system used across 10+ projects\n• Conducted user research for Fortune 500 client",
        technologies_used="Figma, Adobe Creative Suite, InVision, Miro, Google Analytics",
        company_website="https://creativeagencypro.com"
    )
    
    JobHistory.objects.create(
        person=person2,
        company="Design Studio Alpha",
        position="UX/UI Designer",
        employment_type="FULL_TIME",
        location="Los Angeles, CA",
        start_date=date(2018, 8, 1),
        end_date=date(2019, 12, 31),
        description="Designed user interfaces for mobile and web applications. Collaborated with developers to ensure design feasibility.",
        achievements="• Designed mobile app with 4.8 App Store rating\n• Improved user onboarding flow reducing drop-off by 25%\n• Created design documentation and style guides",
        technologies_used="Sketch, Adobe Creative Suite, InVision, Principle",
    )
    
    JobHistory.objects.create(
        person=person2,
        company="Marketing Solutions Inc",
        position="Digital Marketing Specialist",
        employment_type="FULL_TIME",
        location="Los Angeles, CA",
        start_date=date(2016, 9, 1),
        end_date=date(2018, 7, 31),
        description="Managed digital marketing campaigns for B2B and B2C clients. Created content strategy and social media campaigns.",
        achievements="• Increased client organic traffic by 150% through SEO\n• Managed $50K monthly ad budget with 4.2x ROAS\n• Grew social media following by 300% across platforms",
        technologies_used="Google Analytics, Google Ads, Facebook Ads, WordPress, Mailchimp",
    )
    
    # Projects for Person 1
    Project.objects.create(
        person=person1,
        title="E-commerce Platform",
        description="Built a comprehensive e-commerce platform with advanced features including real-time inventory management, payment processing, and analytics dashboard. Supports multiple vendors and provides detailed sales analytics.",
        project_type="PROFESSIONAL",
        status="COMPLETED",
        start_date=date(2022, 1, 1),
        end_date=date(2022, 8, 30),
        is_featured=True,
        technologies_used="Django, React, PostgreSQL, Redis, Stripe API, AWS",
        github_url="https://github.com/johndoe/ecommerce-platform",
        live_url="https://demo-ecommerce.example.com",
        order=1
    )
    
    Project.objects.create(
        person=person1,
        title="Task Management SaaS",
        description="Developed a collaborative task management application with real-time updates, team collaboration features, and project analytics. Supports multiple workspaces and integrations.",
        project_type="PERSONAL",
        status="IN_PROGRESS",
        start_date=date(2023, 6, 1),
        is_featured=True,
        technologies_used="Next.js, TypeScript, Supabase, Tailwind CSS, Vercel",
        github_url="https://github.com/johndoe/task-manager",
        live_url="https://task-manager-demo.vercel.app",
        order=2
    )
    
    Project.objects.create(
        person=person1,
        title="Open Source Django Package",
        description="Created and maintain a Django package for advanced user authentication with social login, two-factor authentication, and role-based permissions. Used by 500+ developers.",
        project_type="OPEN_SOURCE",
        status="COMPLETED",
        start_date=date(2021, 3, 1),
        end_date=date(2021, 9, 30),
        is_featured=False,
        technologies_used="Django, Python, OAuth, TOTP",
        github_url="https://github.com/johndoe/django-auth-plus",
        order=3
    )
    
    # Projects for Person 2
    Project.objects.create(
        person=person2,
        title="Mobile Banking App Redesign",
        description="Complete UX/UI redesign of a mobile banking application serving 2M+ users. Conducted extensive user research and usability testing to improve user experience and increase engagement.",
        project_type="PROFESSIONAL",
        status="COMPLETED",
        start_date=date(2022, 3, 1),
        end_date=date(2022, 12, 15),
        is_featured=True,
        technologies_used="Figma, Adobe XD, Principle, Maze, UserTesting",
        live_url="https://bankingapp-case-study.example.com",
        order=1
    )
    
    Project.objects.create(
        person=person2,
        title="Design System for SaaS Platform",
        description="Created a comprehensive design system with 100+ components, design tokens, and documentation. Used across 15+ products in the company ecosystem.",
        project_type="PROFESSIONAL",
        status="COMPLETED",
        start_date=date(2021, 8, 1),
        end_date=date(2022, 2, 28),
        is_featured=True,
        technologies_used="Figma, Storybook, Zeroheight, Adobe Illustrator",
        live_url="https://design-system.example.com",
        order=2
    )
    
    Project.objects.create(
        person=person2,
        title="Personal Portfolio Website",
        description="Designed and developed a responsive portfolio website showcasing UX case studies and design work. Features smooth animations and optimized performance.",
        project_type="PERSONAL",
        status="COMPLETED",
        start_date=date(2023, 1, 1),
        end_date=date(2023, 3, 30),
        is_featured=False,
        technologies_used="Figma, Webflow, Adobe After Effects",
        live_url="https://janedoe.design",
        order=3
    )
    
    print("Sample data loaded successfully!")
    print(f"Created {Person.objects.count()} people")
    print(f"Created {Education.objects.count()} education records")
    print(f"Created {Expertise.objects.count()} expertise records")
    print(f"Created {JobHistory.objects.count()} job history records")
    print(f"Created {Project.objects.count()} projects")

if __name__ == "__main__":
    load_sample_data()
