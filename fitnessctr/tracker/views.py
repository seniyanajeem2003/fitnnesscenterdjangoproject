from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.contrib import messages
from django.utils import timezone
from .forms import SignUpForm, WeightEntryForm
from .models import wellness
from datetime import datetime


def home(request):
    return render(request, 'home.html')


def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('weight_list')
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'login.html')


@login_required(login_url='login')
def add_weight(request):
    today = timezone.now().date()
    if wellness.objects.filter(user=request.user, date_added=today).exists():
        messages.error(request, "You can add only one weight per day.")
        return redirect('weight_list')

    if request.method == 'POST':
        form = WeightEntryForm(request.POST)
        if form.is_valid():
            weight_entry = form.save(commit=False)
            weight_entry.user = request.user
            weight_entry.save()
            messages.success(request, "Weight added successfully!")
            return redirect('weight_list')
    else:
        form = WeightEntryForm()
    return render(request, 'add_weight.html', {'form': form})


@login_required(login_url='login')
def weight_list(request):
    weights = wellness.objects.filter(user=request.user).order_by('-date_added')
    paginator = Paginator(weights, 1)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'weight_list.html', {'page_obj': page_obj})


@login_required(login_url='login')
def edit_weight(request, pk):
    weight_entry = get_object_or_404(wellness, pk=pk, user=request.user)
    if request.method == 'POST':
        form = WeightEntryForm(request.POST, instance=weight_entry)
        if form.is_valid():
            form.save()
            return redirect('weight_list')
    else:
        form = WeightEntryForm(instance=weight_entry)
    return render(request, 'add_weight.html', {'form': form})


@login_required(login_url='login')
def delete_weight(request, pk):
    weight_entry = get_object_or_404(wellness, pk=pk, user=request.user)
    if request.method == 'POST':
        weight_entry.delete()
        return redirect('weight_list')
    return render(request, 'delete.html', {'weight_entry': weight_entry})


@login_required(login_url='login')
def weight_difference(request):
    weights = []
    loss = None
    start = end = None
    if request.method == 'POST':
        start = request.POST.get('start_date')
        end = request.POST.get('end_date')
        weights = wellness.objects.filter(
            user=request.user, date_added__range=[start, end]
        ).order_by('date_added')
        if weights.count() >= 2:
            loss = weights.first().weight - weights.last().weight
    return render(request, 'weight_difference.html', {
        'weights': weights,
        'diff': loss,
        'start': start,
        'end': end
    })

def logout_view(request):
    logout(request)
    return redirect('login')

