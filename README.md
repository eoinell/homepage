# Joint Homepage

A beautiful, responsive homepage for you and your wife built with Django, PostgreSQL, and HTMX.

## Features

- 🏠 Joint homepage showcasing both profiles
- 📚 Education history management
- 💼 Professional experience tracking
- 🛠️ Skills and expertise showcase
- 🚀 Project portfolio with filtering
- 📱 Responsive design with modern UI
- ⚡ HTMX for dynamic interactions
- 🐳 Docker deployment ready
- 🔒 Admin interface for content management

## Tech Stack

- **Backend**: Django 4.2, PostgreSQL, SQLAlchemy
- **Frontend**: HTML5, CSS3, Bootstrap 5, HTMX
- **Styling**: Custom CSS with modern design patterns
- **Database**: PostgreSQL with comprehensive models
- **Deployment**: Docker, Docker Compose, Nginx
- **Python Management**: UV (Astral)

## Quick Start

### Prerequisites

- [uv](https://docs.astral.sh/uv/) for Python environment management
- Docker and Docker Compose for deployment

### Development Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd homepage
   ```

2. **Set up Python environment with uv**
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   uv pip install -e .
   ```

3. **Install development dependencies**
   ```bash
   uv pip install -e ".[dev]"
   ```

4. **Set up environment variables**
   ```bash
   cp env.example .env
   # Edit .env with your settings
   ```

5. **Run with Docker Compose (recommended)**
   ```bash
   docker-compose up --build
   ```

   Or run locally:
   ```bash
   # Start PostgreSQL (adjust connection in .env)
   uv run python manage.py makemigrations
   uv run python manage.py migrate
   uv run python manage.py createsuperuser
   uv run python manage.py runserver
   ```

6. **Load sample data (optional)**
   ```bash
   uv run python manage.py shell < load_sample_data.py
   ```

### Production Deployment

1. **Build and deploy with Docker**
   ```bash
   # Update environment variables for production
   docker-compose -f docker-compose.yml up -d
   ```

2. **Access the application**
   - Homepage: http://localhost
   - Admin: http://localhost/admin (admin/admin123 for sample data)

## Project Structure

```
homepage/
├── homepage/           # Django project settings
├── profiles/          # Main app with models and views
├── templates/         # HTML templates
│   ├── base.html     # Base template
│   ├── profiles/     # Profile-specific templates
│   └── partials/     # HTMX partial templates
├── static/           # Static files (CSS, JS, images)
├── media/            # User uploads
├── docker-compose.yml # Docker configuration
├── Dockerfile        # Container definition
├── nginx.conf        # Nginx configuration
├── pyproject.toml    # Python project configuration
└── load_sample_data.py # Sample data loader
```

## Models

### Person
- Basic profile information (name, title, bio, contact)
- Profile image and social links
- Location and activity status

### Education
- Degree, institution, field of study
- Start/end dates, GPA
- Current status and description

### Expertise
- Skills categorized by type (Programming, Framework, Database, etc.)
- Proficiency levels (Beginner to Expert)
- Years of experience and descriptions
- Featured skills highlighting

### JobHistory
- Company, position, employment type
- Location and date ranges
- Achievements and technologies used
- Company website links

### Project
- Title, description, project type
- Status tracking (Planning to Completed)
- Technologies used, GitHub/live URLs
- Featured projects and custom ordering

## Customization

### Adding Your Information

1. **Update sample data**: Edit `load_sample_data.py` with your actual information
2. **Admin interface**: Use `/admin` to add/edit content through the web interface
3. **Templates**: Customize templates in `templates/profiles/` for layout changes
4. **Styling**: Modify `static/css/style.css` for design customization

### Environment Configuration

Key environment variables in `.env`:

```bash
DEBUG=False                          # Set to False for production
SECRET_KEY=your-secret-key-here     # Generate a secure secret key
ALLOWED_HOSTS=yourdomain.com        # Your production domain
DB_NAME=homepage                    # Database name
DB_USER=postgres                    # Database user
DB_PASSWORD=secure-password         # Database password
DB_HOST=db                          # Database host (db for Docker)
DB_PORT=5432                        # Database port
```

## Features in Detail

### Responsive Design
- Mobile-first approach with Bootstrap 5
- Custom CSS animations and transitions
- Optimized for all screen sizes

### HTMX Integration
- Dynamic content loading without page refreshes
- Smooth transitions between sections
- Progressive enhancement approach

### Admin Interface
- Full CRUD operations for all models
- Bulk operations and filtering
- User-friendly forms with validation

### Performance
- Optimized static file serving with Nginx
- Database query optimization
- Lazy loading for images
- Gzip compression enabled

## Development Commands

```bash
# Database operations
uv run python manage.py makemigrations
uv run python manage.py migrate
uv run python manage.py createsuperuser

# Development server
uv run python manage.py runserver

# Static files
uv run python manage.py collectstatic

# Load sample data
uv run python manage.py shell < load_sample_data.py

# Code formatting
uv run black .
uv run isort .
uv run flake8

# Testing
uv run pytest
```

## Deployment Notes

### Docker Deployment
The application is designed to be deployed using Docker. The included configuration provides:

- **Web container**: Django application with Gunicorn
- **Database container**: PostgreSQL with persistent storage
- **Nginx container**: Reverse proxy and static file serving
- **SSL ready**: Uncomment HTTPS configuration in nginx.conf

### Environment Setup
1. Copy `env.example` to `.env`
2. Update all placeholder values
3. Generate a secure `SECRET_KEY`
4. Set `DEBUG=False` for production
5. Configure your domain in `ALLOWED_HOSTS`

### Database Backups
```bash
# Backup
docker-compose exec db pg_dump -U postgres homepage > backup.sql

# Restore
docker-compose exec -T db psql -U postgres homepage < backup.sql
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## License

This project is private and intended for personal use.

## Support

For questions or issues, please contact [your.email@example.com](mailto:your.email@example.com).
