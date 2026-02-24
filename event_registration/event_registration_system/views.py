from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Event, Student, Registration

# Create your views here.
# check if user is admin (superuser)
def is_admin(user):
    return user.is_superuser

def home(request):
    return render(request, 'home.html')

def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user and user.is_superuser:
            login(request, user)
            return redirect('admin_dashboard')

        return render(request, 'admin_login.html', {
            'error': 'Invalid admin credentials'
        })

    return render(request, 'admin_login.html')

def admin_logout(request):
    logout(request)
    return redirect('admin_login')

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    events = Event.objects.all()
    return render(request, 'admin_dashboard.html', {'events': events})

def create_event(request):
  return render(request, 'create.html')

def create_event(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        date = request.POST.get('date')
        location = request.POST.get('location')
        audience = request.POST.get('audience')
        sr_high_strand = request.POST.get('sr_high_strand') or None
        college_department = request.POST.get('college_department') or None

        Event.objects.create(
            name=name,
            date=date,
            location=location,
            audience=audience,
            sr_high_strand=sr_high_strand,
            college_department=college_department
        )

        return redirect('admin_dashboard')  # go back to home after creating event

    return render(request, 'create.html')


# Update (Edit Event)
def edit_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == 'POST':
        event.name = request.POST.get('name')
        event.date = request.POST.get('date')
        event.location = request.POST.get('location')
        event.audience = request.POST.get('audience')
        event.sr_high_strand = request.POST.get('sr_high_strand') or None
        event.college_department = request.POST.get('college_department') or None
        event.save()
        return redirect('admin_dashboard')

    return render(request, 'edit.html', {'event': event})


# Delete Event
def delete_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.method == 'POST':
        event.delete()
        return redirect('admin_dashboard')
    return render(request, 'delete.html', {'event': event})