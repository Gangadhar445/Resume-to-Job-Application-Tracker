# Resume-to-Job Application Tracker

A full-stack web application that helps users organize, manage, and track job applications throughout the hiring process. The platform provides secure user authentication, application management, status tracking, and dashboard analytics to simplify job search activities.

## Features

### Authentication

* User Registration
* User Login
* User Logout
* Password Hashing using bcrypt
* Session-Based Authentication
* Protected Routes

### Job Application Management

* Add Job Applications
* View All Applications
* Edit Existing Applications
* Delete Applications
* User-Specific Application Storage

### Application Tracking

Track applications through multiple stages:

* Saved
* Applied
* Assessment
* Interview
* Offer
* Rejected

### Dashboard Analytics

* Total Applications Count
* Status-Based Statistics
* Application Overview Table
* Color-Coded Status Indicators
* Flash Messages for User Actions

## Tech Stack

### Backend

* Python
* FastAPI
* SQLAlchemy ORM
* SQLite

### Frontend

* Jinja2 Templates
* HTML5
* CSS3
* JavaScript

### Authentication & Security

* Passlib (bcrypt)
* Session Middleware
* Environment Variables (.env)

## Project Structure

```text
ResumeJobTracker/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── config.py
│   ├── models.py
│   ├── schemas.py
│   ├── security.py
│   │
│   ├── routes/
│   │   ├── auth.py
│   │   └── jobs.py
│   │
│   └── templates/
│       ├── base.html
│       ├── login.html
│       ├── register.html
│       ├── dashboard.html
│       ├── add_job.html
│       └── edit_job.html
│
├── static/
│    └─ css/
│       └── style.css
│  
│
├── resume_tracker.db
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## Database Design

### Users Table

| Column          | Type     |
| --------------- | -------- |
| id              | Integer  |
| username        | String   |
| email           | String   |
| hashed_password | String   |
| created_at      | DateTime |

### Job Applications Table

| Column       | Type        |
| ------------ | ----------- |
| id           | Integer     |
| company_name | String      |
| role         | String      |
| location     | String      |
| job_url      | String      |
| applied_date | Date        |
| status       | String      |
| notes        | Text        |
| created_at   | DateTime    |
| user_id      | Foreign Key |

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd ResumeJobTracker
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### macOS/Linux

```bash
source venv/bin/activate
```

#### Windows

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root.

```env
SECRET_KEY=your_secret_key_here
DATABASE_URL=sqlite:///./resume_tracker.db
```

## Run Application

```bash
uvicorn app.main:app --reload
```

Application URL:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates Swagger documentation.

```text
http://127.0.0.1:8000/docs
```

## Workflow

1. Register a new account.
2. Login with your credentials.
3. Access the dashboard.
4. Add job applications.
5. Update application status throughout the hiring process.
6. Edit or delete applications when needed.
7. Monitor progress using dashboard analytics.

## Future Enhancements

* PostgreSQL Support
* Search and Filter Applications
* Resume Upload Integration
* Email Notifications
* Application Deadlines Tracking
* Export Applications to CSV/Excel
* Responsive Mobile UI
* Dark Mode
* REST API Versioning
* Docker Deployment

## Learning Outcomes

This project demonstrates practical experience with:

* Backend Development using FastAPI
* SQLAlchemy ORM and Database Design
* Authentication and Session Management
* CRUD Operations
* Server-Side Rendering with Jinja2
* Form Handling and Validation
* Dashboard Development
* Software Project Structuring
* Secure Password Management

## Author

Bandaru Bala Gangadhar
