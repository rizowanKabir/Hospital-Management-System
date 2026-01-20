# 🏥 Hospital Management System

A simple web-based Hospital Management System built with Django and Python.

## 🚀 Quick Start

### Installation

```bash
# Clone repository
git clone https://github.com/rizowanKabir/hospital-management-system.git
cd hospital-management-system

# Create virtual environment
python -m venv env
source env/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install django pillow
pip install mysqlclient

# Setup database
python manage.py makemigrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Run server
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

## ✨ Features

- **Patient Management**: Registration, profile, appointments
- **Doctor Management**: Dashboard, patient appointments
- **Appointment System**: Book, view, cancel appointments
- **Admin Panel**: Complete system control
- **Responsive Design**: Works on all devices

## 🛠️ Tech Stack

- Python 3.8+
- Django 5.0
- Bootstrap 5
- mysql

## 📁 Project Structure

```
hospital_management/
├── hospital/               # Main app
│   ├── models.py          # Database models
│   ├── views.py           # Views
│   ├── forms.py           # Forms
│   └── templates/         # HTML templates
├── media/                 # Uploaded files
├── manage.py
└── requirements.txt
```

## 👤 Default Login

After setup:
- Admin: http://127.0.0.1:8000/admin/
- Patients: Register at homepage
- Doctors: Add through admin panel


## 👨‍💻 Author

**Rizowan Kabir**
- GitHub: [rizowanKabir](https://github.com/yourusername)
