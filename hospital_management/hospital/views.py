from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Q
from .models import Doctor, Patient, Appointment, Department, MedicalRecord
from .forms import PatientRegistrationForm, AppointmentForm, UserLoginForm
from datetime import datetime

#Create your view here

def home(request):
    departments = Department.objects.all()[:6]
    doctors = Doctor.objects.all()[:8]
    context = {
        'departments': departments,
        'doctors': doctors,
    }
    return render(request, 'hospital/home.html', context)

def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                if hasattr(user, 'doctor'):
                    return redirect('doctor_dashboard')
                elif hasattr(user, 'patient'):
                    return redirect('patient_dashboard')
                else:
                    return redirect('admin:index')
            else:
                messages.error(request, 'Invalid username or password')
    else:
        form = UserLoginForm()
    return render(request, 'hospital/login.html', {'form': form})

def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully')
    return redirect('home')

def patient_register(request):
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name']
            )
            patient = Patient.objects.create(
                user=user,
                date_of_birth=form.cleaned_data['date_of_birth'],
                gender=form.cleaned_data['gender'],
                blood_group=form.cleaned_data['blood_group'],
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data['address'],
                emergency_contact=form.cleaned_data['emergency_contact'],
                medical_history=form.cleaned_data.get('medical_history', ''),
                profile_picture=form.cleaned_data.get('profile_picture')
            )
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
    else:
        form = PatientRegistrationForm()
    return render(request, 'hospital/register.html', {'form': form})

@login_required
def patient_dashboard(request):
    patient = get_object_or_404(Patient, user=request.user)
    appointments = Appointment.objects.filter(patient=patient).order_by('-appointment_date')
    upcoming = appointments.filter(status__in=['pending', 'confirmed'], 
                                   appointment_date__gte=datetime.now().date())
    past = appointments.filter(Q(status='completed') | Q(appointment_date__lt=datetime.now().date()))
    
    context = {
        'patient': patient,
        'upcoming_appointments': upcoming[:5],
        'past_appointments': past[:5],
        'total_appointments': appointments.count(),
    }
    return render(request, 'hospital/patient_dashboard.html', context)

@login_required
def doctor_dashboard(request):
    doctor = get_object_or_404(Doctor, user=request.user)
    appointments = Appointment.objects.filter(doctor=doctor).order_by('-appointment_date')
    today_appointments = appointments.filter(appointment_date=datetime.now().date())
    pending = appointments.filter(status='pending')
    
    context = {
        'doctor': doctor,
        'today_appointments': today_appointments,
        'pending_appointments': pending[:10],
        'total_patients': appointments.values('patient').distinct().count(),
    }
    return render(request, 'hospital/doctor_dashboard.html', context)

def doctors_list(request):
    doctors = Doctor.objects.all()
    departments = Department.objects.all()
    
    dept = request.GET.get('department')
    search = request.GET.get('search')
    
    if dept:
        doctors = doctors.filter(department_id=dept)
    if search:
        doctors = doctors.filter(
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search) |
            Q(specialization__icontains=search)
        )
    
    context = {
        'doctors': doctors,
        'departments': departments,
    }
    return render(request, 'hospital/doctors_list.html', context)

def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    return render(request, 'hospital/doctor_detail.html', {'doctor': doctor})

@login_required
def book_appointment(request, doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    patient = get_object_or_404(Patient, user=request.user)
    
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = patient
            appointment.doctor = doctor
            appointment.save()
            messages.success(request, 'Appointment booked successfully!')
            return redirect('patient_dashboard')
    else:
        form = AppointmentForm()
    
    context = {
        'form': form,
        'doctor': doctor,
    }
    return render(request, 'hospital/book_appointment.html', context)

@login_required
def appointment_detail(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    
    # Check if user has permission
    if hasattr(request.user, 'patient'):
        if appointment.patient.user != request.user:
            messages.error(request, 'You do not have permission to view this appointment')
            return redirect('patient_dashboard')
    elif hasattr(request.user, 'doctor'):
        if appointment.doctor.user != request.user:
            messages.error(request, 'You do not have permission to view this appointment')
            return redirect('doctor_dashboard')
    
    return render(request, 'hospital/appointment_detail.html', {'appointment': appointment})

@login_required
def cancel_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    
    if hasattr(request.user, 'patient') and appointment.patient.user == request.user:
        appointment.status = 'cancelled'
        appointment.save()
        messages.success(request, 'Appointment cancelled successfully')
        return redirect('patient_dashboard')
    
    messages.error(request, 'You do not have permission to cancel this appointment')
    return redirect('home')

def departments_list(request):
    departments = Department.objects.all()
    return render(request, 'hospital/departments_list.html', {'departments': departments})

def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)
    doctors = Doctor.objects.filter(department=department)
    context = {
        'department': department,
        'doctors': doctors,
    }
    return render(request, 'hospital/department_detail.html', context)