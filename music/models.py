from django.db import models
from django.contrib.auth import get_user_model

class Artist(models.Model):
    name = models.CharField(max_length=200)
    def __str__(self):
        return self.name

class Track(models.Model):
    title = models.CharField(max_length=255)
    artist = models.ForeignKey(Artist, on_delete=models.SET_NULL, null=True, blank=True)
    audio_file = models.FileField(upload_to='tracks/')
    cover = models.ImageField(upload_to='covers/', null=True, blank=True)
    duration = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.title} — {self.artist}"

class Playlist(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    tracks = models.ManyToManyField(Track, blank=True)
    def __str__(self):
        return f"{self.name} ({self.user})"
