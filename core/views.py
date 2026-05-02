from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from datetime import date

from .models import Patient, Doctor, Appointment
from .forms import PatientForm, DoctorForm, AppointmentForm


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Invalid username or password.')
    return render(request, 'core/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    today = date.today()
    stats = {
        'total_patients': Patient.objects.count(),
        'total_doctors': Doctor.objects.count(),
        'total_appointments': Appointment.objects.count(),
        'today_appointments': Appointment.objects.filter(date=today).count(),
        'available_doctors': Doctor.objects.filter(available=True).count(),
        'scheduled': Appointment.objects.filter(status='scheduled').count(),
    }
    recent_appointments = Appointment.objects.select_related('patient', 'doctor').order_by('-created_at')[:5]
    recent_patients = Patient.objects.order_by('-created_at')[:5]
    return render(request, 'core/dashboard.html', {
        'stats': stats,
        'recent_appointments': recent_appointments,
        'recent_patients': recent_patients,
        'today': today,
    })


# ── PATIENT VIEWS ──────────────────────────────────────────────────────────────

@login_required
def patient_list(request):
    query = request.GET.get('q', '')
    patients = Patient.objects.all()
    if query:
        patients = patients.filter(Q(name__icontains=query) | Q(email__icontains=query))
    return render(request, 'core/patient_list.html', {'patients': patients, 'query': query})


@login_required
def patient_add(request):
    form = PatientForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Patient added successfully.')
        return redirect('patient_list')
    return render(request, 'core/patient_form.html', {'form': form, 'title': 'Add Patient'})


@login_required
def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    appointments = patient.appointments.select_related('doctor').order_by('-date')
    return render(request, 'core/patient_detail.html', {'patient': patient, 'appointments': appointments})


@login_required
def patient_edit(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    form = PatientForm(request.POST or None, instance=patient)
    if form.is_valid():
        form.save()
        messages.success(request, 'Patient updated successfully.')
        return redirect('patient_detail', pk=pk)
    return render(request, 'core/patient_form.html', {'form': form, 'title': 'Edit Patient'})


@login_required
def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.delete()
        messages.success(request, 'Patient deleted.')
        return redirect('patient_list')
    return render(request, 'core/confirm_delete.html', {'object': patient, 'type': 'Patient'})


# ── DOCTOR VIEWS ───────────────────────────────────────────────────────────────

@login_required
def doctor_list(request):
    query = request.GET.get('q', '')
    doctors = Doctor.objects.all()
    if query:
        doctors = doctors.filter(Q(name__icontains=query) | Q(specialization__icontains=query))
    return render(request, 'core/doctor_list.html', {'doctors': doctors, 'query': query})


@login_required
def doctor_add(request):
    form = DoctorForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Doctor added successfully.')
        return redirect('doctor_list')
    return render(request, 'core/doctor_form.html', {'form': form, 'title': 'Add Doctor'})


@login_required
def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    appointments = doctor.appointments.select_related('patient').order_by('-date')
    return render(request, 'core/doctor_detail.html', {'doctor': doctor, 'appointments': appointments})


@login_required
def doctor_edit(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    form = DoctorForm(request.POST or None, instance=doctor)
    if form.is_valid():
        form.save()
        messages.success(request, 'Doctor updated successfully.')
        return redirect('doctor_detail', pk=pk)
    return render(request, 'core/doctor_form.html', {'form': form, 'title': 'Edit Doctor'})


@login_required
def doctor_delete(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        doctor.delete()
        messages.success(request, 'Doctor deleted.')
        return redirect('doctor_list')
    return render(request, 'core/confirm_delete.html', {'object': doctor, 'type': 'Doctor'})


# ── APPOINTMENT VIEWS ──────────────────────────────────────────────────────────

@login_required
def appointment_list(request):
    query = request.GET.get('q', '')
    status = request.GET.get('status', '')
    appointments = Appointment.objects.select_related('patient', 'doctor')
    if query:
        appointments = appointments.filter(
            Q(patient__name__icontains=query) | Q(doctor__name__icontains=query)
        )
    if status:
        appointments = appointments.filter(status=status)
    return render(request, 'core/appointment_list.html', {
        'appointments': appointments,
        'query': query,
        'status': status,
    })


@login_required
def appointment_add(request):
    form = AppointmentForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Appointment scheduled successfully.')
        return redirect('appointment_list')
    return render(request, 'core/appointment_form.html', {'form': form, 'title': 'Schedule Appointment'})


@login_required
def appointment_edit(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    form = AppointmentForm(request.POST or None, instance=appointment)
    if form.is_valid():
        form.save()
        messages.success(request, 'Appointment updated.')
        return redirect('appointment_list')
    return render(request, 'core/appointment_form.html', {'form': form, 'title': 'Edit Appointment'})


@login_required
def appointment_delete(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        appointment.delete()
        messages.success(request, 'Appointment deleted.')
        return redirect('appointment_list')
    return render(request, 'core/confirm_delete.html', {'object': appointment, 'type': 'Appointment'})
