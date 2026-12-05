
# DevTrack - Engineering Issue Tracker

## Project Description

DevTrack is a Django-based backend API for tracking engineering issues.

It allows users to create reporters, register issues, assign priorities,
and track issue statuses.

Data is stored in JSON files.

## Technologies Used

- Python
- Django
- JSON
- Object-Oriented Programming

## Project Structure

```text
DevTrack/
├── manage.py
├── reporters.json
├── issues.json
├── requirements.txt
├── README.md
├── devtrack/
│   ├── settings.py
│   └── urls.py
└── issues/
    ├── models.py
    ├── views.py
    └── urls.py
```

## Installation

1. Clone the repository.

2. Install dependencies:

   pip install -r requirements.txt

3. Run the server:

   python manage.py runserver

4. Open:

   http://127.0.0.1:8000/

## API Endpoints

### Reporter APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/reporters/ | Create reporter |
| GET | /api/reporters/ | Get all reporters |
| GET | /api/reporters/?id=1 | Get reporter by ID |

### Issue APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/issues/ | Create issue |
| GET | /api/issues/ | Get all issues |
| GET | /api/issues/?id=1 | Get issue by ID |
| GET | /api/issues/?status=open | Filter issues by status |

## OOP Concepts Used

### Abstraction
BaseEntity is an abstract class containing validate().

### Inheritance
Reporter and Issue inherit from BaseEntity.

CriticalIssue and LowPriorityIssue inherit from Issue.

### Method Overriding
CriticalIssue and LowPriorityIssue override describe().

### Encapsulation
Each entity stores its own attributes and validation behavior.

## Design Decision

I used JSON files instead of a database because the assignment
requires file-based storage. This keeps the project simple and
makes it easy to understand how data is stored and retrieved.

## API Testing

API endpoints were tested using the browser and terminal curl commands.

Add screenshots of successful and failed requests here.

## Author

Harish Sontakke
