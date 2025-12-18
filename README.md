# ATS - Applicant Tracking System

A Django-based Applicant Tracking System (ATS) for managing job postings, applications, and recruiter-applicant interactions.

## Features

- **User Authentication**: User registration and login with role-based access (Recruiter/Applicant)
- **Job Management**: Create, edit, and delete job postings (Recruiter only)
- **Job Search**: Search jobs by title, description, or location
- **Applications**: Apply for jobs with resume and cover letter uploads
- **Application Tracking**: View and manage applications with status updates
- **User Profiles**: User roles (Recruiter/Applicant) and contact information
- **Responsive Design**: Bootstrap-based UI for mobile and desktop

## Project Structure

```
ATS/
├── manage.py                 # Django management script
├── db.sqlite3               # SQLite database
├── ATS/                     # Main project settings
│   ├── __init__.py
│   ├── asgi.py             # ASGI config
│   ├── settings.py         # Django settings
│   ├── urls.py             # Root URL configuration
│   └── wsgi.py             # WSGI config
├── myapp/                  # Main Django app
│   ├── models.py           # Database models (Job, Application, UserProfile)
│   ├── views.py            # View logic
│   ├── urls.py             # App URL patterns
│   ├── forms.py            # Django forms
│   ├── admin.py            # Django admin configuration
│   ├── migrations/         # Database migrations
│   └── templates/myapp/    # HTML templates
│       ├── base.html
│       ├── home.html
│       ├── job_list.html
│       ├── job_detail.html
│       ├── create_job.html
│       ├── edit_job.html
│       ├── delete_job_confirm.html
│       ├── apply_job.html
│       ├── my_applications.html
│       ├── view_applications.html
│       ├── recruiter_dashboard.html
│       ├── register.html
│       └── login.html
└── media/
    └── resumes/            # Uploaded resume files
```

## Technologies Used

- **Backend**: Django 3.x+, Python 3.x
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Features**: Django ORM, Forms, Authentication, File Uploads

## Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd ATS
```

### 2. Create a Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install django
```

### 4. Apply Migrations
```bash
python manage.py migrate
```

### 5. Create a Superuser (Admin)
```bash
python manage.py createsuperuser
```

## Running the Project

### Start the Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

### Access Admin Panel
```
http://127.0.0.1:8000/admin/
```
Login with your superuser credentials.

## Usage

### For Recruiters
1. **Register** as a Recruiter
2. **Create Job Postings** with title, description, location, and required skills
3. **View Applications** for each job posting
4. **Update Application Status** (Pending, Shortlisted, Rejected, Hired)
5. **Access Dashboard** to manage all jobs and applications

### For Applicants
1. **Register** as an Applicant
2. **Browse Available Jobs** - use the search bar to filter by title, description, or location
3. **View Job Details** for more information
4. **Apply for Jobs** - upload resume and optional cover letter
5. **Track Applications** - view the status of all submitted applications

## Database Models

### Job
- title, description, location
- required_skills
- is_active (soft delete)
- created_by (Recruiter)
- created_at, updated_at

### Application
- job, applicant
- status (Pending, Shortlisted, Rejected, Hired)
- full_name, email, contact
- resume, cover_letter (file uploads)
- applied_at, updated_at

### UserProfile
- user (One-to-One with User)
- role (Recruiter/Applicant)
- contact

## Key Views

| View | URL | Description |
|------|-----|-------------|
| job_list | `/jobs/` | List all jobs with search |
| job_detail | `/jobs/<id>/` | View job details |
| create_job | `/jobs/create/` | Create new job (Recruiter) |
| apply_job | `/jobs/<id>/apply/` | Apply for a job |
| view_applications | `/jobs/<id>/applications/` | View job applications (Recruiter) |
| recruiter_dashboard | `/dashboard/recruiter/` | Recruiter dashboard |

## Notes

- Resume files are stored in `media/resumes/`
- The system uses Django's built-in authentication
- Status updates trigger automatic form submission on the applications view
- Search is case-insensitive and searches across multiple fields

## Future Enhancements

- Email notifications for status updates
- Advanced filtering and sorting
- Skill matching algorithm
- Interview scheduling
- Candidate ratings and feedback
