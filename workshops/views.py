
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.core.paginator import Paginator

from .models import Workshop, Profile
from .forms import WorkshopForm
from .auth_forms import SignUpForm, ProfileUpdateForm


# WORKSHOP LIST WITH PAGINATION
def workshop_list(request):
    workshop_list = Workshop.objects.all().order_by('session_date')

    paginator = Paginator(workshop_list, 5)
    page_number = request.GET.get('page')
    workshops = paginator.get_page(page_number)

    return render(request, 'workshops/workshop_list.html', {
        'workshops': workshops
    })


# ADD WORKSHOP
@login_required
def workshop_create(request):
    if request.method == 'POST':
        form = WorkshopForm(request.POST)

        if form.is_valid():
            workshop = form.save(commit=False)
            workshop.created_by = request.user
            workshop.save()
            return redirect('workshop_list')
    else:
        form = WorkshopForm()

    return render(request, 'workshops/workshop_form.html', {
        'form': form
    })


# SIGNUP
def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)

        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            login(request, user)
            return redirect('workshop_list')
    else:
        form = SignUpForm()

    return render(request, 'workshops/signup.html', {
        'form': form
    })


# LOGIN
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect('workshop_list')
    else:
        form = AuthenticationForm()

    return render(request, 'workshops/login.html', {
        'form': form
    })


# LOGOUT
@login_required
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('workshop_list')


# PROFILE AND IMAGE UPLOAD
@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=profile)

    return render(request, 'workshops/profile.html', {
        'form': form,
        'profile': profile
    })

# EDIT WORKSHOP
@login_required
def workshop_update(request, workshop_id):
    workshop = get_object_or_404(
        Workshop,
        id=workshop_id,
        created_by=request.user
    )

    if request.method == 'POST':
        form = WorkshopForm(request.POST, instance=workshop)

        if form.is_valid():
            form.save()
            return redirect('workshop_list')
    else:
        form = WorkshopForm(instance=workshop)

    return render(request, 'workshops/workshop_form.html', {
        'form': form
    })


# DELETE WORKSHOP
@login_required
def workshop_delete(request, workshop_id):
    workshop = get_object_or_404(
        Workshop,
        id=workshop_id,
        created_by=request.user
    )

    if request.method == 'POST':
        workshop.delete()
        return redirect('workshop_list')

    return render(request, 'workshops/workshop_confirm_delete.html', {
        'workshop': workshop
    })
