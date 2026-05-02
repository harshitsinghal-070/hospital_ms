from django.contrib import admin
from .models import Patient, Doctor, Appointment

admin.site.site_header = "MediCore Administration"
admin.site.site_title = "MediCore Admin"
admin.site.index_title = "Hospital Management Panel"


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'blood_group', 'created_at']
    list_filter = ['blood_group', 'created_at']
    search_fields = ['name', 'email', 'phone']
    readonly_fields = ['created_at']


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialization', 'experience_years', 'available', 'email']
    list_filter = ['specialization', 'available']
    search_fields = ['name', 'email']
    list_editable = ['available']
    readonly_fields = ['created_at']


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'date', 'time', 'status']
    list_filter = ['status', 'date']
    search_fields = ['patient__name', 'doctor__name']
    list_editable = ['status']
    readonly_fields = ['created_at']
    date_hierarchy = 'date'
