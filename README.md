# 🌍 Django Travel Agency Management System

A full-featured CRUD (Create, Read, Update, Delete) web application for managing travel destinations and bookings, built with Django and SQLite.

## 📋 Table of Contents

- [Features](#-features)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Screenshots](#-screenshots)
- [Database Schema](#-database-schema)

## ✨ Features

- **Destination Management**: Add, view, update, and delete travel destinations
- **User-Friendly Interface**: Clean and intuitive HTML templates
- **Database Integration**: SQLite database for data persistence
- **Admin Panel**: Django's built-in admin interface for easy management
- **CRUD Operations**: Complete Create, Read, Update, Delete functionality
- **Responsive Design**: Works on desktop and mobile devices

## 🛠️ Technologies Used

- **Backend**: Django 5.x
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3
- **Python**: 3.x

## 📁 Project Structure

```
DJANGOPROJECT/
├── destinations/              # Main app for destination management
│   ├── migrations/           # Database migrations
│   ├── templates/            # HTML templates
│   │   └── destinations/
│   │       ├── base.html
│   │       ├── confirm_delete.html
│   │       ├── form.html
│   │       ├── home.html
│   │       └── list.html
│   ├── __init__.py
│   ├── admin.py              # Admin configuration
│   ├── forms.py              # Django forms
│   ├── models.py             # Database models
│   ├── urls.py               # URL routing
│   └── views.py              # View logic
├── .gitignore                # Git ignore file
└── README.md                 # Project documentation
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git

### Setup Steps

1. **Clone the repository**

```bash
git clone https://github.com/amine823/DjangoCRUD.git
cd django-voyage-project
```

2. **Create a virtual environment**

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**

```bash
pip install django
# Or if you have a requirements.txt:
# pip install -r requirements.txt
```

4. **creates initial migrations for your app(s)**

```bash
python manage.py makemigrations
```
4. **Apply migrations**

python manage.py migrate

```bash
python manage.py migrate
```

5. **Create a superuser (for admin access)**

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

6. **Run the development server**

```bash
python manage.py runserver
```

7. **Access the application**

- Main application: `http://127.0.0.1:8000/`
- Admin panel: `http://127.0.0.1:8000/admin/`

## 💻 Usage

### Managing Destinations

1. **View all destinations**: Navigate to the home page to see all available destinations
2. **Add a new destination**: Click on "Add Destination" and fill in the form
3. **Edit a destination**: Click the "Edit" button next to any destination
4. **Delete a destination**: Click the "Delete" button and confirm the action

### Admin Panel

Access the Django admin panel at `/admin/` to:
- Manage destinations with advanced filtering
- View and edit database entries
- Manage user accounts

## 📸 Screenshots

```
### Home Page

### Add Destination

### Destination List

```

## 🗄️ Database Schema

### Destination Model

| Field             | Type          | Description                |
|-------------------|---------------|----------------------------|
| nom               | CharField     | Primary key (auto)         |
| pays              | CharField     | Country name               |
| description       | TextField     | Destination details        |
| prix_depart       | DecimalField  | departure price            |
| prix_voyage       | DecimalField  | Trip price                 |
| image             | CharField     | Creation timestamp         |
| promotion         | BooleanField  | Last update timestamp      |
| percentatge_promo | IntegerField  | Last update timestamp      |
| date_creation     | DateTimeField | Last update timestamp      |


## 👨‍💻 Author
**Amine Ezzeddine**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/amine-ezzeddine-8b5a71223/)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/amine823)
- Email: amine.ezzeddine8@gmail.com

## 🙏 Acknowledgments

- Django Documentation
- Django Community
- Stack Overflow Community

---
