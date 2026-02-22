from rest_framework.serializers import ModelSerializer
from MobileAppCompanion.models import SongModel

class SongSerializer(ModelSerializer):
    class Meta: 
        model = SongModel
        fields = ['id', 'title', 'artist', 'album', 'duration']
