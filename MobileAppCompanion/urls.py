from django.urls import path
from MobileAppCompanion.views import *

urlpatterns = [
    path('song/', SongViewSet.as_view({'get': 'list'}), name='app-song'),
]