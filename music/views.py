from django.shortcuts import render
from rest_framework import generics, filters
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Denomination, Category, Song, SongSubmission
from .serializers import DenominationSerializer, CategorySerializer, SongSerializer, SongSubmissionSerializer

def home_app(request):
    return render(request, 'index.html')

class DenominationListAPI(generics.ListAPIView):
    queryset = Denomination.objects.all()
    serializer_class = DenominationSerializer

class CategoryListAPI(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class SongListAPI(generics.ListAPIView):
    serializer_class = SongSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'artist_or_choir', 'lyrics']

    def get_queryset(self):
        queryset = Song.objects.all().order_by('-created_at')
        denomination_id = self.request.query_params.get('denomination')
        if denomination_id:
            queryset = queryset.filter(denomination_id=denomination_id)
        return queryset

class SongSubmissionCreateAPI(generics.CreateAPIView):
    queryset = SongSubmission.objects.all()
    serializer_class = SongSubmissionSerializer

@api_view(['POST'])
def increment_song_view(request, pk):
    try:
        song = Song.objects.get(pk=pk)
        song.views_count += 1
        song.save(update_fields=['views_count'])
        return Response({'status': 'success'})
    except Song.DoesNotExist:
        return Response({'status': 'error'}, status=404)