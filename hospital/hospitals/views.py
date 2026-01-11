from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Doctor, Patient, Appointment

def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('/dashboard')
    return render(request, 'hospitals/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    return render(request, 'hospitals/dashboard.html', {
        'doctor_count': Doctor.objects.count(),
        'patient_count': Patient.objects.count(),
        'appointment_count': Appointment.objects.count(),
    })

@login_required
def add_doctor(request):
    if request.method == "POST":
        Doctor.objects.create(
            name=request.POST['name'],
            department=request.POST['department'],
            phone=request.POST['phone']
        )
        return redirect('doctor_list')
    return render(request, 'hospitals/add_doctor.html')

@login_required
def doctor_list(request):
    return render(request, 'hospitals/doctor_list.html', {
        'doctors': Doctor.objects.all()
    })

@login_required
def add_patient(request):
    if request.method == "POST":
        Patient.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            gender=request.POST['gender'],
            phone=request.POST['phone']
        )
        return redirect('patient_list')
    return render(request, 'hospitals/add_patient.html')

@login_required
def patient_list(request):
    return render(request, 'hospitals/patient_list.html', {
        'patients': Patient.objects.all()
    })

@login_required
def appointment(request):
    if request.method == "POST":
        Appointment.objects.create(
            doctor_id=request.POST['doctor'],
            patient_id=request.POST['patient'],
            date=request.POST['date']
        )
    return render(request, 'hospitals/appointments.html', {
        'doctors': Doctor.objects.all(),
        'patients': Patient.objects.all(),
        'appointments': Appointment.objects.all()
    })
