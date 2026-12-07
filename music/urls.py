from django.urls import path
from .views import DenominationListAPI, CategoryListAPI, SongListAPI, SongSubmissionCreateAPI, increment_song_view

urlpatterns = [
    path('denominations/', DenominationListAPI.as_view(), name='api-denominations'),
    path('categories/', CategoryListAPI.as_view(), name='api-categories'),
    path('songs/', SongListAPI.as_view(), name='api-songs'),
    path('submit-song/', SongSubmissionCreateAPI.as_view(), name='api-submit-song'),
    path('songs/<int:pk>/view/', increment_song_view, name='api-song-view'),
]