# Employee Management REST API

## 📌 Project Overview

The Employee Management REST API is a backend application developed using Python, Django, and Django REST Framework.

It provides RESTful APIs to manage employee and department information efficiently. The system supports employee registration, authentication, employee records management, department management, and secure access using JWT authentication.

## 🎯 Project Objectives

- To manage employee information efficiently.
- To organize employees department-wise.
- To provide secure REST APIs.
- To implement authentication and role-based authorization.
- To perform CRUD operations on employees and departments.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Backend Framework:** Django
- **API Framework:** Django REST Framework
- **Database:** PostgreSQL
- **Authentication:** JWT (SimpleJWT)
- **ORM:** Django ORM
- **API Testing:** Postman
- **Development Environment:** Visual Studio Code

## ✨ Key Features

### 1. Employee Management
- Create new employee records.
- Retrieve all employee records.
- Retrieve individual employee details.
- Update employee information.
- Delete employee records.
- Search employees by name.
- Filter employees by department.

### 2. Department Management
- Create departments.
- Retrieve department details.
- Update department information.
- Delete departments.
- View employees belonging to a particular department.

### 3. Authentication and Authorization
- User Registration.
- JWT Login Authentication.
- Access Token and Refresh Token.
- Secure password hashing.
- Role-Based Access Control.
- Custom permissions for protected APIs.

### 4. Data Validation and Error Handling
- Unique email validation.
- Positive salary validation.
- Employee and department relationship validation.
- Custom structured exception handling.

## 🗄️ Database Design

The project uses PostgreSQL as its relational database.

### Employee Table
Stores employee information such as:
- Employee ID
- Employee Name
- Email
- Contact Details
- Department
- Designation
- Salary
- Joining Date
- Employment Status

### Department Table
Stores department information such as:
- Department ID
- Department Name
- Description
- Department Head
- Department Status

**Relationship:** One department can have multiple employees. Employee records are linked to departments using a Foreign Key relationship.

## 📂 Project Structure

```text
Employee-Management-REST-API/
│
├── employee_management/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── employees/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── services.py
│   ├── permissions.py
│   └── ...
│
├── manage.py
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yogita-nalawade/Employee-Management-REST-API.git
```

### 2. Navigate to Project Directory

```bash
cd Employee-Management-REST-API
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

Install the required project packages. If a `requirements.txt` file is available:

```bash
pip install -r requirements.txt
```

Install the PostgreSQL driver if required:

```bash
python -m pip install "psycopg[binary]"
```

### 5. Configure PostgreSQL

- Install and start PostgreSQL.
- Create the project database.
- Configure the database name, username, password, host, and port in Django settings.
- Keep database credentials secure and do not upload them to GitHub.

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

The backend server will run at:

`http://127.0.0.1:8000/`

API base URL:

`http://127.0.0.1:8000/api/`

## 🔐 Security

- JWT-based authentication.
- Secure password hashing.
- Role-based permissions.
- Protected API endpoints.
- Token-based access to authorized resources.

## 🧪 API Testing

The REST APIs are tested using Postman.

The following HTTP methods are used:

- GET – Retrieve records.
- POST – Create records.
- PUT – Update complete records.
- PATCH – Update specific fields.
- DELETE – Remove records.

Authentication and authorization are also tested using valid, invalid, and expired JWT tokens.

## 🚀 Future Enhancements

- Employee attendance management.
- Employee performance tracking.
- Reporting and analytics.
- Email notifications.
- Advanced employee search and filtering.

## 👩‍💻 Developer

**Yogita Nalawade**

GitHub: https://github.com/yogita-nalawade

## 📌 Project Purpose

This project demonstrates backend development skills, REST API design, database management, authentication, authorization, and CRUD operations using Python and Django REST Framework.

---

**Employee Management REST API – Simplifying Employee and Department Management.**
