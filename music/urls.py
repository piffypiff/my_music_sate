from django.urls import path
from . import views

app_name = 'music'

urlpatterns = [
    path('', views.index, name='index'),
    path('track/<int:pk>/', views.track_detail, name='track_detail'),
    path('upload/', views.upload_track, name='upload'),
    path('library/', views.library, name='library'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
]
