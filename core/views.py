
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Project, Profile
from .forms import RegisterForm, ProjectUpdateForm


# ---------------- HOME PAGE ----------------

def home(request):
    return render(request, 'home.html')


# ---------------- EXPLORE PROJECTS ----------------

def explore(request):

    projects = Project.objects.all()

    search = request.GET.get('search')

    if search:
        projects = projects.filter(title__icontains=search)

    return render(
        request,
        'explore.html',
        {'projects': projects}
    )


# ---------------- UPLOAD PROJECT ----------------

@login_required
def upload(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user,
        defaults={'role': 'Buyer'}
    )

    if profile.role != 'Creator':
        messages.error(
            request,
            'Only Creators can upload projects.'
        )
        return redirect('buyer_dashboard')

    if request.method == 'POST':

        Project.objects.create(
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            category=request.POST.get('category'),
            technology=request.POST.get('technology'),
            price=request.POST.get('price', 0),
            creator=request.user
        )

        messages.success(
            request,
            'Project uploaded successfully!'
        )

        return redirect('creator_dashboard')

    return render(request, 'upload.html')


# ---------------- PROJECT DETAILS ----------------

def detail(request, id):

    project = get_object_or_404(Project, id=id)

    return render(
        request,
        'detail.html',
        {'project': project}
    )


# ---------------- USER REGISTRATION ----------------

def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)

            user.set_password(
                form.cleaned_data['password']
            )

            user.save()

            Profile.objects.create(
                user=user,
                role=form.cleaned_data['role']
            )

            messages.success(
                request,
                'Registration successful! Please login.'
            )

            return redirect('login')

    else:
        form = RegisterForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )


# ---------------- USER LOGIN ----------------

def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        else:

            messages.error(
                request,
                'Invalid username or password!'
            )

    return render(request, 'login.html')


# ---------------- USER LOGOUT ----------------

@login_required
def user_logout(request):

    if request.method == 'POST':
        logout(request)

    return redirect('home')


# ---------------- MAIN DASHBOARD ----------------

@login_required
def dashboard(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user,
        defaults={'role': 'Buyer'}
    )

    if profile.role == 'Creator':
        return redirect('creator_dashboard')

    return redirect('buyer_dashboard')


# ---------------- CREATOR DASHBOARD ----------------

@login_required
def creator_dashboard(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user,
        defaults={'role': 'Buyer'}
    )

    if profile.role != 'Creator':
        return redirect('buyer_dashboard')

    projects = Project.objects.filter(
        creator=request.user
    )

    return render(
        request,
        'creator_dashboard.html',
        {'projects': projects}
    )


# ---------------- BUYER DASHBOARD ----------------

@login_required
def buyer_dashboard(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user,
        defaults={'role': 'Buyer'}
    )

    if profile.role != 'Buyer':
        return redirect('creator_dashboard')

    return render(
        request,
        'buyer_dashboard.html'
    )


# ---------------- MY PROJECTS ----------------

@login_required
def my_projects(request):

    projects = Project.objects.filter(
        creator=request.user
    )

    return render(
        request,
        'my_projects.html',
        {'projects': projects}
    )


# ---------------- EDIT PROJECT ----------------

@login_required
def edit_project(request, id):

    project = get_object_or_404(
        Project,
        id=id,
        creator=request.user
    )

    if request.method == 'POST':

        form = ProjectUpdateForm(
            request.POST,
            request.FILES,
            instance=project
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Project updated successfully!'
            )

            return redirect('creator_dashboard')

    else:

        form = ProjectUpdateForm(
            instance=project
        )

    return render(
        request,
        'edit_project.html',
        {'form': form}
    )


# ---------------- DELETE PROJECT ----------------

@login_required
def delete_project(request, id):

    project = get_object_or_404(
        Project,
        id=id,
        creator=request.user
    )

    if request.method == 'POST':

        project.delete()

        messages.success(
            request,
            'Project deleted successfully!'
        )

        return redirect('creator_dashboard')

    return render(
        request,
        'delete_project.html',
        {'project': project}
    )
