from rest_framework.mixins import CreateModelMixin, RetrieveModelMixin, UpdateModelMixin, ListModelMixin
from rest_framework.viewsets import GenericViewSet
from MobileAppCompanion.models import SongModel
from MobileAppCompanion.serializers import SongSerializer

class SongViewSet(CreateModelMixin, RetrieveModelMixin, UpdateModelMixin, ListModelMixin, GenericViewSet):
    queryset = SongModel.objects.all()
    serializer_class = SongSerializer
