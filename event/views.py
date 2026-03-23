from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout

from django.utils.decorators import method_decorator
from django.views.generic import TemplateView, ListView, DetailView
from django.utils import timezone
from .models import Event, EventRegistration, EventResult
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic.edit import UpdateView, DeleteView
from django.contrib.auth.models import User
from django.urls import reverse
from django.contrib.auth import get_user_model, authenticate, login
from django.db.models import Q
from django import forms
from .forms import EventForm, EventRegistrationForm, PositionForm
from datetime import datetime


def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

@login_required(login_url='Login')
def student_dashboard(request):
    return render(request,'student_dashboard.html')

@login_required(login_url='Login')
def faculty_dashboard(request):
    return render(request,'faculty_dashboard.html')


User = get_user_model()

def student_registration(request):
    errors = {}
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password1 = request.POST.get('password', '').strip()
        password2 = request.POST.get('confirm_password', '').strip()
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()

        if not username:
            errors['username'] = "Username field is required"
        elif len(username) <= 8:
            errors['username'] = "Username must have a length of at least 8 characters"
        else:
            is_used = User.objects.filter(username=username).exists()
            if is_used:
                errors['username'] = "This username is already taken"


         # Validate password
        if not password1:
            errors['password'] = "Password field is required"
        elif len(password1) < 8:
            errors['password'] = "Password must have a length of at least 8 characters"

        # Validate confirm password
        if not password2:
            errors['confirm_password'] = "Confirm Password field is required"
        elif password1 != password2:
            errors['confirm_password'] = "Passwords don't match"

        

        if not email:
            errors['email'] = "Email field is required"
        else:
            is_used = User.objects.filter(Q(username=username) | Q(email=email)).exists()
            if is_used:
                if User.objects.filter(username=username).exists():
                    errors['username'] = "This username is already taken"
                if User.objects.filter(email=email).exists():
                    errors['email'] = "This email is already taken"

        if not first_name:
            errors['first_name'] = "First name field is required"

        is_valid = len(errors.keys()) == 0
        if is_valid:
            user = User.objects.create_user(
                email=email,
                username=username,
                first_name=first_name,
                last_name=last_name,
                password=password1
            )
            user = authenticate(request, username=username, password=password1)
            login(request, user)
            return redirect('Login')  # Redirect to the index page upon successful signup

    return render(request, 'student_registration.html', {'errors': errors})          


def Login(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            if user.is_staff:
                login(request,user)
                return redirect('faculty_dashboard')
            else:
                login(request,user)
                return redirect('student_dashboard')
        else:
            return HttpResponse("Username or Password is incorrect!!")
    return render(request,'Login.html')


def Logout(request):
    logout(request)
    return redirect('index')





@login_required(login_url='Login')
def my_account(request):
    # Get event registrations for the current user
    event_registrations = EventRegistration.objects.filter(user=request.user)
    
    # Pass event registrations to the template context
    context = {
        'event_registrations': event_registrations
    }
   
    return render(request, 'my_account.html', context)

def ongoing_events(request):
    ongoing_events = Event.objects.filter(starts_at__lte=timezone.now(), ends_at__gte=timezone.now())
    return render(request, 'ongoing_events.html', {'ongoing_events': ongoing_events})


def upcoming_events(request):
    # Get the queryset of upcoming events
    upcoming_events_queryset = Event.objects.filter(registration_closes_at__gt=datetime.now())
   
    # Get the current user
    current_user = request.user
   
    # Iterate through the upcoming events queryset and add information about user registration
    for event in upcoming_events_queryset:
        if EventRegistration.objects.filter(event=event, user=current_user).exists():
            # If the user is registered for this event, set user_has_registered to True
            event.user_has_registered = True
        else:
            # If the user is not registered for this event, set user_has_registered to False
            event.user_has_registered = False
    
    # Pass the current time and updated upcoming events queryset to the template context
    context = {
        'upcoming_events': upcoming_events_queryset,
        'now': datetime.now(),  # Pass the current time
    }
   
    return render(request, 'upcoming_events.html', context)


@login_required
def register_event(request, event_id):
    event = Event.objects.get(pk=event_id)
    user = request.user
    
    if request.method == 'POST':
        # Process form submission
        registration = EventRegistration(event=event, user=user, registration_date=timezone.now())
        registration.save()
        messages.success(request, 'Registration successful!')
        return redirect('register_event_success')

    context = {
        'event': event,
        'user': user
    }

    return render(request, 'register_event.html', context)

@login_required
def register_event_success(request):
    return render(request, 'register_event_success.html')

from django.shortcuts import render
from .models import EventResult

def published_results(request):
    # Fetch all event results for the current user
    results = EventResult.objects.filter(user=request.user)
    return render(request, 'published_results.html', {'results': results})



#facultydashboard



def faculty_dashboard(request):
    events = Event.objects.all()  # Fetch all events from the database
    return render(request, 'faculty_dashboard.html', {'events': events})

@login_required(login_url='Login')
def user_list(request):
    users = User.objects.all()
    return render(request, 'user_list.html', {'users': users})


#AddEvents


def add_event(request):
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('add_event_success')
    else:
        form = EventForm()
    return render(request, 'add_event.html', {'form': form})

def add_event_success(request):
    return render(request, 'add_eventsuccess.html')


#editevent

def edit_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    form = EventForm(instance=event)  # Initialize form outside the if block
    
    if request.method == 'POST':
        if 'delete' in request.POST:  # Check if delete button is clicked
            event.delete()
            return redirect('delete_success')  # Redirect to delete success page
        
        elif 'update' in request.POST:  # Check if update button is clicked
            form = EventForm(request.POST, instance=event)
            if form.is_valid():
                event = form.save(commit=False)
                event.status = 'Updated'  # Update status to 'Updated'
                event.save()
                return redirect('update_success')  # Redirect to update success page
    
    return render(request, 'edit_event.html', {'form': form, 'event': event})


def update_success(request):
    return render(request, 'update_success.html')

def delete_success(request):
    return render(request, 'delete_success.html')




#eventlist

from django.db.models import Case, When, BooleanField

def event_list(request):
    current_date = timezone.now()
    ongoing_events = Event.objects.filter(starts_at__lte=current_date, ends_at__gte=current_date).order_by('-starts_at') \
        .annotate(disable_edit=Case(
            When(ends_at__lt=current_date, then=True),
            default=False,
            output_field=BooleanField(),
        ))

    return render(request, 'event_list.html', {'events': ongoing_events})


#eventresult

def event_results(request):
    event_results = EventResult.objects.all()
    return render(request, 'event_results.html', {'event_results': event_results})



#participants registered


def event_participants(request):
    # Fetch all event registrations
    participants = EventRegistration.objects.all()
   
    # Pass participants data to the template
    context = {
        'participants': participants
    }
   
    return render(request, 'event_participants.html', context)

#result entry



def result_entry(request):
    if request.method == 'POST':
        # Handle form submission
        user_id = request.POST.get('user_id')
        event_id = request.POST.get('event_id')
        position = request.POST.get('position')

        # Create EventResult object and save it to the database
        EventResult.objects.create(user_id=user_id, event_id=event_id, position=position)

        # Redirect to the submit successful page
        return redirect('submit_successful')
    else:
        # If the request method is not POST, display the result entry form
        events = Event.objects.all()  # Fetch all events
        return render(request, 'result_entry.html', {'events': events})

def submit_successful(request):
    return render(request, 'submit_successful.html')
