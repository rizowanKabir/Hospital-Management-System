from django.contrib import admin
from .models import Department, Doctor, Patient, Appointment, MedicalRecord

#Register Your model here

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at']

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'department', 'specialization', 'phone', 'consultation_fee']
    list_filter = ['department', 'experience_years']
    search_fields = ['user__first_name', 'user__last_name', 'specialization', 'phone']
    
    def get_full_name(self, obj):
        return f"Dr. {obj.user.get_full_name()}"
    get_full_name.short_description = 'Doctor Name'

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'gender', 'blood_group', 'phone', 'created_at']
    list_filter = ['gender', 'blood_group', 'created_at']
    search_fields = ['user__first_name', 'user__last_name', 'phone']
    
    def get_full_name(self, obj):
        return obj.user.get_full_name()
    get_full_name.short_description = 'Patient Name'

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'appointment_date', 'appointment_time', 'status', 'created_at']
    list_filter = ['status', 'appointment_date', 'created_at']
    search_fields = ['patient__user__first_name', 'patient__user__last_name', 
                     'doctor__user__first_name', 'doctor__user__last_name']
    date_hierarchy = 'appointment_date'
    
    fieldsets = (
        ('Appointment Details', {
            'fields': ('patient', 'doctor', 'appointment_date', 'appointment_time', 'reason')
        }),
        ('Status & Medical Info', {
            'fields': ('status', 'diagnosis', 'prescription')
        }),
    )

@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'created_at', 'next_visit']
    list_filter = ['created_at', 'next_visit']
    search_fields = ['patient__user__first_name', 'patient__user__last_name',
                     'doctor__user__first_name', 'doctor__user__last_name', 'diagnosis']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Patient & Doctor Info', {
            'fields': ('patient', 'doctor', 'appointment')
        }),
        ('Medical Information', {
            'fields': ('diagnosis', 'prescription', 'notes', 'next_visit')
        }),
    )
