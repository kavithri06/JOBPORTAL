# Job Portal — Django + MySQL

A full-featured job portal where Job Seekers can browse and apply for jobs,
and Recruiters can post jobs and manage applications.

---

## PROJECT STRUCTURE

```
jobportal/
│
├── jobportal/           ← Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── jobs/                ← Main app (models, views, forms)
│   ├── models.py        ← Profile, Job, Application models
│   ├── views.py         ← All page logic
│   ├── forms.py         ← JobForm, ApplicationForm, SearchForm
│   ├── urls.py          ← URL routes for jobs
│   └── admin.py
│
├── accounts/            ← Login, Register, Profile app
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── templates/           ← All HTML files
│   ├── base.html        ← Main layout with navbar
│   ├── jobs/
│   │   ├── home.html
│   │   ├── job_list.html
│   │   ├── job_detail.html
│   │   ├── post_job.html
│   │   ├── apply_job.html
│   │   ├── my_applications.html
│   │   ├── recruiter_dashboard.html
│   │   └── job_applications.html
│   └── accounts/
│       ├── login.html
│       ├── register.html
│       └── profile.html
│
├── media/resumes/       ← Uploaded resumes go here
├── requirements.txt
└── manage.py
```

---

## HOW TO RUN — STEP BY STEP

### Step 1: Install Python
Make sure Python 3.10+ is installed. Check with:
```
python --version
```

### Step 2: Install MySQL
- Download MySQL from: https://dev.mysql.com/downloads/installer/
- Install and remember your root password

### Step 3: Create the Database
Open MySQL command line and run:
```sql
CREATE DATABASE jobportal_db;
```

### Step 4: Update settings.py
Open jobportal/settings.py and change:
```python
'USER': 'root',          # your MySQL username
'PASSWORD': 'your_password',   # your MySQL password
```

### Step 5: Create a virtual environment
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

### Step 6: Install dependencies
```bash
pip install -r requirements.txt
```

Note: If mysqlclient fails to install on Windows, run:
```
pip install mysqlclient --only-binary :all:
```
Or install from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#mysqlclient

### Step 7: Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 8: Create admin user
```bash
python manage.py createsuperuser
```
Enter username, email, password when asked.

### Step 9: Start the server
```bash
python manage.py runserver
```

### Step 10: Open browser
Go to: http://127.0.0.1:8000

Admin panel: http://127.0.0.1:8000/admin

---

## HOW IT WORKS — FULL EXPLANATION

### 1. MODELS (jobs/models.py)

**Profile model**
- Every user (Django's built-in User) gets a Profile
- Profile stores the role: either 'seeker' or 'recruiter'
- Created automatically when someone registers

**Job model**
- Stores job title, company, location, description, requirements, salary
- Linked to a recruiter (User) using ForeignKey
- job_type can be full_time, part_time, internship, freelance
- is_active flag controls if job shows on site

**Application model**
- Links a Job and a User (applicant) together
- Stores uploaded resume file, cover letter, and status
- Status starts as 'pending', recruiter can change to reviewed/accepted/rejected
- unique_together ensures one user can apply to a job only once

---

### 2. AUTHENTICATION (accounts/)

**Register**
- Uses Django's built-in UserCreationForm, extended with email, name, role
- After saving the user, also creates a Profile with selected role
- Logs the user in automatically after registration

**Login**
- Uses Django's authenticate() to check credentials
- If valid, calls login() to create a session
- Supports ?next= redirect so user lands back where they were

**Logout**
- Calls logout() which clears the session

---

### 3. VIEWS (jobs/views.py)

**home** — Shows latest 6 jobs on the landing page

**job_list** — Shows all active jobs with search/filter
- Keyword search uses Django Q objects to search in title AND description at the same time
- Location filter: case-insensitive partial match
- Job type filter: exact match

**job_detail** — Shows full job info
- Checks if the logged-in user already applied
- Shows Apply button only to job seekers (not recruiters)
- Shows Delete button only to the recruiter who posted it

**post_job** — @login_required, recruiter only
- Checks the user's Profile role before allowing access
- Saves the job with recruiter = request.user

**apply_job** — @login_required
- Checks for duplicate application before saving
- Handles file upload (resume) using request.FILES
- enctype="multipart/form-data" is needed in the HTML form for file upload to work

**my_applications** — Job seeker sees all their applications and current status

**recruiter_dashboard** — Recruiter sees all jobs they posted with application counts

**job_applications** — Recruiter sees list of applicants for a specific job
- Can download resumes
- Can change application status using a dropdown

---

### 4. FORMS (jobs/forms.py)

**JobForm** — ModelForm for creating jobs, fields match Job model

**ApplicationForm** — ModelForm with resume FileField and cover letter

**JobSearchForm** — Plain Form (no model), just used to read GET parameters for filtering

---

### 5. TEMPLATES

All pages extend base.html which has the navbar, messages display, and footer.
Bootstrap 5 is loaded from CDN so no need to install anything extra.

The navbar shows different links depending on:
- Whether user is logged in
- Whether user is a recruiter or job seeker

---

### 6. FILE UPLOADS

Resumes are stored in: media/resumes/
Django serves these files in development when DEBUG=True
The MEDIA_URL and MEDIA_ROOT settings control where files go

---

### 7. ADMIN PANEL

Go to /admin/ and log in with your superuser account.
You can manage all Users, Profiles, Jobs, and Applications from there.
Useful for testing — you can manually create jobs, change application statuses, etc.

---

## COMMON ERRORS & FIXES

**"No module named 'MySQLdb'"**
→ Run: pip install mysqlclient

**"Access denied for user root"**
→ Check your MySQL password in settings.py

**"Table doesn't exist"**
→ Run: python manage.py migrate

**"CSRF verification failed"**
→ Make sure every POST form has {% csrf_token %} inside it

**Resume not showing / media files 404**
→ Make sure MEDIA_URL and MEDIA_ROOT are set in settings.py
→ Make sure urls.py includes the static/media URL patterns
