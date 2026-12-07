from rest_framework import serializers
from .models import Denomination, Category, Song, SongSubmission

class DenominationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Denomination
        fields = ['id', 'name', 'icon']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class SongSerializer(serializers.ModelSerializer):
    denomination_name = serializers.CharField(source='denomination.name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    thumbnail = serializers.SerializerMethodField()

    class Meta:
        model = Song
        fields = [
            'id', 'title', 'artist_or_choir', 'denomination', 'denomination_name',
            'category', 'category_name', 'thumbnail', 'youtube_video_id',
            'video_file', 'audio_file', 'lyrics', 'views_count'
        ]

    def get_thumbnail(self, obj):
        if obj.cover_image:
            request = self.context.get('request')
            return request.build_absolute_uri(obj.cover_image.url) if request else obj.cover_image.url
        if obj.youtube_video_id:
            return f"https://img.youtube.com/vi/{obj.youtube_video_id}/hqdefault.jpg"
        return "https://cdn-icons-png.flaticon.com/512/3844/3844724.png"

class SongSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SongSubmission
        fields = ['sender_name', 'phone_or_whatsapp', 'song_title', 'denomination_name', 'youtube_or_drive_link']