import os
import re
from django.db import models
from django.core.files.base import ContentFile

class Denomination(models.Model):
    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='denominations/', blank=True, null=True)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Song(models.Model):
    title = models.CharField(max_length=200)
    artist_or_choir = models.CharField(max_length=200)
    denomination = models.ForeignKey(Denomination, on_delete=models.CASCADE, related_name='songs')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Picha ya jalada (hiari kama kuna YouTube link, itatumia thumbnail ya YouTube!)
    cover_image = models.ImageField(upload_to='covers/', blank=True, null=True)
    
    # Link ya YouTube (Mfano: https://youtu.be/xyz123)
    youtube_url = models.URLField(blank=True, null=True, help_text="Weka link ya YouTube hapa")
    youtube_video_id = models.CharField(max_length=50, blank=True, null=True, editable=False)

    # Mafaili ya moja kwa moja (kama unayo)
    video_file = models.FileField(upload_to='videos/', blank=True, null=True)
    audio_file = models.FileField(upload_to='audios/', blank=True, null=True)
    
    lyrics = models.TextField(blank=True, null=True)
    views_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.artist_or_choir}"

    def extract_youtube_id(self, url):
        # Inatoa ID kutoka kwenye link yoyote ya YouTube (watch?v=, youtu.be/, shorts/)
        pattern = r'(?:v=|\/)([0-9A-Za-z_-]{11}).*'
        match = re.search(pattern, url)
        return match.group(1) if match else None

    def save(self, *args, **kwargs):
        if self.youtube_url:
            self.youtube_video_id = self.extract_youtube_id(self.youtube_url)
        else:
            self.youtube_video_id = None
        super().save(*args, **kwargs)

class SongSubmission(models.Model):
    """Maombi ya waimbaji wanaotaka nyimbo zao ziwekwe kwenye app"""
    sender_name = models.CharField(max_length=150)
    phone_or_whatsapp = models.CharField(max_length=50)
    song_title = models.CharField(max_length=200)
    denomination_name = models.CharField(max_length=100)
    youtube_or_drive_link = models.URLField(blank=True, null=True)
    is_approved = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.song_title} ({self.sender_name})"