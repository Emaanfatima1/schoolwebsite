from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import AdmissionForm, ContactForm, LoginForm
from .models import News, Achievement, Gallery, Admission, Teacher, Event, ContactMessage, StudentProfile


def home(request):
    return render(request, 'home.html', {
        'news': News.objects.all()[:4],
        'achievements': Achievement.objects.all()[:3],
        'events': Event.objects.all()[:3],
    })

def about(request):
    return render(request, 'about.html')

def admissions(request):
    form = AdmissionForm()
    if request.method == 'POST':
        form = AdmissionForm(request.POST)
        if form.is_valid():
            Admission.objects.create(
                full_name=form.cleaned_data['full_name'],
                email=form.cleaned_data['email'],
                phone=form.cleaned_data['phone'],
                gender=form.cleaned_data['gender'],
                course=form.cleaned_data['course'],
                date_of_birth=form.cleaned_data.get('date_of_birth'),
                message=form.cleaned_data.get('message', ''),
            )
            messages.success(request, '✅ Application submitted! We will contact you within 2 working days.')
            return redirect('admissions')
    return render(request, 'admissions.html', {'form': form})

def admissions_list(request):
    return render(request, 'admissions_list.html', {
        'admissions': Admission.objects.all(),
    })

def contact(request):
    form = ContactForm()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            ContactMessage.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                subject=form.cleaned_data['subject'],
                message=form.cleaned_data['message'],
            )
            messages.success(request, '✅ Message sent! We will get back to you soon.')
            return redirect('contact')
    return render(request, 'contact.html', {'form': form})

def gallery(request):
    return render(request, 'gallery.html', {
        'images': Gallery.objects.all(),
    })

def teachers(request):
    return render(request, 'teachers.html', {
        'teachers': Teacher.objects.all(),
    })

def events(request):
    return render(request, 'events.html', {
        'events': Event.objects.all(),
    })

def student_login(request):
    if request.user.is_authenticated:
        return redirect('student_dashboard')
    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password'],
            )
            if user:
                login(request, user)
                return redirect('student_dashboard')
            else:
                messages.error(request, '❌ Invalid username or password.')
    return render(request, 'login.html', {'form': form})

def student_logout(request):
    logout(request)
    return redirect('home')

@login_required(login_url='/login/')
def student_dashboard(request):
    try:
        profile = StudentProfile.objects.get(user=request.user)
    except StudentProfile.DoesNotExist:
        profile = None
    return render(request, 'dashboard.html', {
        'profile': profile,
        'admissions_count': Admission.objects.count(),
        'events_count': Event.objects.count(),
        'news_count': News.objects.count(),
        'recent_events': Event.objects.all()[:5],
        'recent_news': News.objects.all()[:5],
    })