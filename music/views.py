from django.shortcuts import render, get_object_or_404, redirect
from .models import Track
from .forms import TrackUploadForm, SearchForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

def index(request):
    form = SearchForm(request.GET)
    tracks = Track.objects.order_by('-created_at')[:20]
    if form.is_valid() and form.cleaned_data.get('q'):
        q = form.cleaned_data['q']
        tracks = Track.objects.filter(title__icontains=q) | Track.objects.filter(artist__name__icontains=q)
    return render(request, 'music/index.html', {'tracks': tracks, 'form': form})

def track_detail(request, pk):
    track = get_object_or_404(Track, pk=pk)
    return render(request, 'music/track_detail.html', {'track': track})

@login_required
def upload_track(request):
    if request.method == 'POST':
        form = TrackUploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('music:library')
    else:
        form = TrackUploadForm()
    return render(request, 'music/upload.html', {'form': form})

@login_required
def library(request):
    tracks = Track.objects.all()[:200]
    return render(request, 'music/library.html', {'tracks': tracks})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('music:index')
    else:
        form = AuthenticationForm()
    return render(request, 'music/login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('music:index')
