from django.db import models

class SongModel(models.Model):
    title = models.CharField(max_length=255)
    artist = models.ManyToManyField('ArtistModel', on_delete=models.CASCADE, blank=True, null=True)
    album = models.ManyToManyField('AlbumModel', blank=True, null=True)
    duration = models.IntegerField()

    def __str__(self):
        return f"{self.title} by {self.artist}"