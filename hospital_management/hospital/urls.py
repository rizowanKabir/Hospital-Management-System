from django.urls import path
from . import views

urlpatterns = [
    # Home and Auth
    path('', views.home, name='home'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.patient_register, name='register'),
    
    # Dashboards
    path('patient/dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('doctor/dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    
    # Doctors
    path('doctors/', views.doctors_list, name='doctors_list'),
    path('doctor/<int:pk>/', views.doctor_detail, name='doctor_detail'),
    
    # Appointments
    path('appointment/book/<int:doctor_id>/', views.book_appointment, name='book_appointment'),
    path('appointment/<int:pk>/', views.appointment_detail, name='appointment_detail'),
    path('appointment/<int:pk>/cancel/', views.cancel_appointment, name='cancel_appointment'),
    
    # Departments
    path('departments/', views.departments_list, name='departments_list'),
    path('department/<int:pk>/', views.department_detail, name='department_detail'),
]