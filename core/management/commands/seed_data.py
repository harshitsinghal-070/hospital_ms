"""
Management command to seed the database with sample data.
Run: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Patient, Doctor, Appointment
from datetime import date, time


class Command(BaseCommand):
    help = 'Seed database with sample data'

    def handle(self, *args, **kwargs):
        # Admin user
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@hospital.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Created admin user (admin / admin123)'))

        # Doctors
        doctors_data = [
            ('Sarah Mitchell', 'sarah@hospital.com', '555-0101', 'cardiology', 12),
            ('James Walker', 'james@hospital.com', '555-0102', 'neurology', 8),
            ('Priya Sharma', 'priya@hospital.com', '555-0103', 'pediatrics', 15),
            ('Carlos Mendez', 'carlos@hospital.com', '555-0104', 'orthopedics', 10),
            ('Emily Chen', 'emily@hospital.com', '555-0105', 'dermatology', 6),
        ]

        doctors = []
        for name, email, phone, spec, exp in doctors_data:
            d, created = Doctor.objects.get_or_create(email=email, defaults={
                'name': name, 'phone': phone, 'specialization': spec, 'experience_years': exp
            })
            doctors.append(d)
            if created:
                self.stdout.write(f'  Doctor: Dr. {name}')

        # Patients
        patients_data = [
            ('Alice Johnson', 'alice@email.com', '555-1001', date(1985, 3, 22), 'A+', '123 Elm Street'),
            ('Bob Thompson', 'bob@email.com', '555-1002', date(1972, 7, 14), 'O-', '456 Oak Avenue'),
            ('Maria Garcia', 'maria@email.com', '555-1003', date(1990, 11, 5), 'B+', '789 Pine Road'),
            ('David Lee', 'david@email.com', '555-1004', date(1965, 1, 30), 'AB+', '321 Maple Drive'),
            ('Sarah Brown', 'sbrown@email.com', '555-1005', date(2000, 6, 18), 'A-', '654 Cedar Lane'),
        ]

        patients = []
        for name, email, phone, dob, blood, address in patients_data:
            p, created = Patient.objects.get_or_create(email=email, defaults={
                'name': name, 'phone': phone, 'date_of_birth': dob,
                'blood_group': blood, 'address': address
            })
            patients.append(p)
            if created:
                self.stdout.write(f'  Patient: {name}')

        # Appointments
        if doctors and patients and Appointment.objects.count() == 0:
            appointments_data = [
                (patients[0], doctors[0], date.today(), time(9, 0), 'Chest pain evaluation', 'scheduled'),
                (patients[1], doctors[1], date.today(), time(10, 30), 'Migraine follow-up', 'completed'),
                (patients[2], doctors[2], date(2025, 5, 10), time(14, 0), 'Child vaccination', 'completed'),
                (patients[3], doctors[3], date(2025, 5, 15), time(11, 0), 'Knee replacement consult', 'scheduled'),
                (patients[4], doctors[4], date(2025, 5, 20), time(15, 30), 'Skin rash assessment', 'scheduled'),
            ]
            for patient, doctor, d, t, reason, status in appointments_data:
                Appointment.objects.create(
                    patient=patient, doctor=doctor, date=d,
                    time=t, reason=reason, status=status
                )
                self.stdout.write(f'  Appointment: {patient.name} → Dr. {doctor.name}')

        self.stdout.write(self.style.SUCCESS('\n✅ Database seeded successfully!'))
        self.stdout.write('   Login: admin / admin123')
