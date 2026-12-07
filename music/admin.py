from django.contrib import admin
from .models import Denomination, Category, Song, SongSubmission

@admin.register(Denomination)
class DenominationAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')

@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist_or_choir', 'denomination', 'category', 'youtube_video_id', 'views_count')
    list_filter = ('denomination', 'category')
    search_fields = ('title', 'artist_or_choir', 'lyrics')

@admin.register(SongSubmission)
class SongSubmissionAdmin(admin.ModelAdmin):
    list_display = ('song_title', 'sender_name', 'denomination_name', 'phone_or_whatsapp', 'is_approved', 'submitted_at')
    list_filter = ('is_approved', 'denomination_name')